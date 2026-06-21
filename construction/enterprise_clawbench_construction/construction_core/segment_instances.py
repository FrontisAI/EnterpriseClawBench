"""Stage 2 — Segment TurnUnits into TaskInstances.

Design:
  1. A small set of crisp, orthogonal rules handles the obvious cases
     (~60-70% of boundaries).
  2. Everything else defaults to "ambig" and is decided by an LLM judge
     (Haiku, cheap, per-pair, cached). With --no-llm, ambig defaults to split
     ("prefer false split over false merge" — codex policy).

Within a single trace we treat all turns as the same logical user — the trace
owner forwards content from various sources, so SPEAKER PREFIXES ARE IGNORED.
Continuation is judged purely on content / artifacts / time gap.

Hard rules (priority order, evaluated against the (prev, curr) pair):

  R-split-1   curr starts with NEW_TASK_PREFIXES                         → split
  R-split-2   curr uses create_container AND gap > [10M+_amount]in                → split
  R-split-3   gap > [10M+_amount]in                                               → split
  R-merge-1   curr matches a CONTINUATION_HINT in first 160 chars        → merge
  R-merge-2   gap < [1M+_amount]in AND (shared artifact OR same workspace dir)    → merge
  R-merge-3   gap < [1M+_amount]in AND lexical_overlap(prev, curr) ≥ 0.18         → merge
  R-merge-4   gap < 90 s  AND len(curr) < 80                             → merge

  default                                                                → ambig
"""
from __future__ import annotations

import argparse
import json
import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from .pipeline_common import DATA_DIR, get_logger, read_jsonl, write_jsonl

log = get_logger("segment")


# ---------- vocabularies ----------

NEW_TASK_PREFIXES = (
    "新问题", "另一个事情", "另一件事", "另一个任务",
    "换一个任务", "换个话题", "换一个", "下一个任务", "下一个事情",
    "下一件事", "我们来做下一", "再来一个", "新需求", "新的问题",
    "下面是另一个", "重新开始",
)

# Hints that suggest the current turn extends the previous task. Keep tight —
# false positives over-merge, which is worse than false splits.
CONTINUATION_HINTS = (
    "继续", "接着", "再加", "再补充", "补充一下",
    "这里改", "改成", "改一下", "调整一下", "调整下",
    "不对", "不太对", "不是这个意思", "理解错了",
    "重做", "重写", "重新生成", "再优化",
    "细化下", "再细化", "再精炼", "格式调整",
    "基于上面", "原基础", "刚才", "上面那", "那份", "那个",
)


# ---------- helpers ----------

_CN_CHAR_RE = re.compile(r"[一-鿿]")
_LATIN_TOKEN_RE = re.compile(r"[a-zA-Z]{3,}")


def lexical_overlap(a: str, b: str) -> float:
    """Jaccard overlap over Chinese unigrams + Latin tokens (lowercased).

    Cheap content-similarity proxy. Returns 0.0 if either side is empty.
    """
    if not a or not b:
        return 0.0

    def tokens(s: str) -> set:
        chars = _CN_CHAR_RE.findall(s)
        words = [w.lower() for w in _LATIN_TOKEN_RE.findall(s)]
        return set(chars + words)

    A, B = tokens(a), tokens(b)
    if not A or not B:
        return 0.0
    return len(A & B) / len(A | B)


def same_workspace(paths_a: List[str], paths_b: List[str]) -> bool:
    """True if any path in the two sets shares a base directory.

    e.g. /root/outputs/X/foo.html and /root/outputs/X/bar.css share base dir.
    """
    def bases(ps):
        out = set()
        for p in ps or []:
            if "/" in p:
                base = p.rsplit("/", 1)[0]
                if base:
                    out.add(base)
        return out

    return bool(bases(paths_a) & bases(paths_b))


def shared_artifact(prev: Dict[str, Any], curr: Dict[str, Any]) -> bool:
    prev_set = set((prev.get("output_files") or []) +
                   (prev.get("input_files") or []))
    curr_set = set((curr.get("output_files") or []) +
                   (curr.get("input_files") or []))
    if prev_set & curr_set:
        return True
    return same_workspace(list(prev_set), list(curr_set))


def starts_with_any(text: str, prefixes) -> bool:
    if not text:
        return False
    s = text.strip().lstrip("*-#> 　\"'`《")
    return any(s.startswith(p) for p in prefixes)


def looks_like_continuation(text: str) -> bool:
    if not text:
        return False
    s = text.strip()
    if starts_with_any(s, NEW_TASK_PREFIXES):
        return False
    head = s[:160]
    return any(hint in head for hint in CONTINUATION_HINTS)


def gap_seconds(prev: Dict[str, Any], curr: Dict[str, Any]) -> Optional[float]:
    a = prev.get("user_ts"); b = curr.get("user_ts")
    if not a or not b:
        return None
    try:
        return (datetime.fromisoformat(b) - datetime.fromisoformat(a)).total_seconds()
    except Exception:
        return None


def used_create_container(turn: Dict[str, Any]) -> bool:
    return (turn.get("tools_used") or {}).get("create_container", 0) > 0


# ---------- rule-based decision ----------

def decide_boundary(prev: Dict[str, Any], curr: Dict[str, Any]) -> Tuple[str, str]:
    """Return (decision, reason). decision ∈ {merge, split, ambig}."""
    text_curr = (curr.get("user_text") or "").strip()
    text_prev = (prev.get("user_text") or "").strip()
    delta = gap_seconds(prev, curr)

    # split rules first
    if starts_with_any(text_curr, NEW_TASK_PREFIXES):
        return "split", "force_break_prefix"
    if used_create_container(curr) and (delta is not None and delta > 10 * 60):
        return "split", "new_container_after_gap"
    if delta is not None and delta > 60 * 60:
        return "split", "gap_gt_[10M+_amount]"

    # merge rules
    if looks_like_continuation(text_curr):
        return "merge", "continuation_keyword"
    if delta is not None and delta < 5 * 60 and shared_artifact(prev, curr):
        return "merge", "gap_lt_[1M+_amount]_shared_artifact"
    if delta is not None and delta < 2 * 60 and lexical_overlap(text_prev, text_curr) >= 0.18:
        return "merge", "gap_lt_[1M+_amount]_text_overlap"
    if delta is not None and delta < 90 and len(text_curr) < 80:
        return "merge", "short_followup_lt_90s"

    return "ambig", "default_new_task"


# ---------- LLM judge for ambig ----------

LLM_BOUNDARY_SYSTEM = (
    "You segment MetaAgent user logs into task instances. Decide whether the "
    "`current_turn` continues the previous task or starts a new task. Be decisive."
)

LLM_BOUNDARY_GUIDANCE = (
    "判定指引：\n"
    "1. 同一文件 / 同一页面 / 同一文档 / 同一客户材料的延续编辑 → continuation\n"
    "2. 用户明显提出新主题 / 新客户 / 新交付物 → new_task\n"
    "3. 短回复（如「好」「调整下」「重新生成」「上面那个」）→ continuation\n"
    "4. 同一份输入文件继续追问 → continuation\n"
    "5. If uncertain, prefer false split over false merge.\n\n"
    "Return strict JSON only: {\"is_continuation\": true|false, "
    "\"confidence\": 0..1, \"reason\": \"<=20字理由\"}"
)


def _shorten(text: Any, n: int) -> str:
    s = str(text or "")
    return s if len(s) <= n else s[:n] + "…"


def build_llm_boundary_prompt(prev: Dict[str, Any], curr: Dict[str, Any]) -> str:
    payload = {
        "previous_turn": {
            "user_text": _shorten(prev.get("user_text"), 1200),
            "final_text_excerpt": _shorten(prev.get("final_text"), 600),
            "input_files": (prev.get("input_files") or [])[:6],
            "output_files": (prev.get("output_files") or [])[:6],
            "tools_used": prev.get("tools_used") or {},
            "ts": prev.get("user_ts"),
        },
        "current_turn": {
            "user_text": _shorten(curr.get("user_text"), 1200),
            "input_files": (curr.get("input_files") or [])[:6],
            "output_files": (curr.get("output_files") or [])[:6],
            "tools_used": curr.get("tools_used") or {},
            "ts": curr.get("user_ts"),
        },
        "gap_seconds": gap_seconds(prev, curr),
    }
    return LLM_BOUNDARY_GUIDANCE + "\n\n" + json.dumps(payload, ensure_ascii=False, indent=2)


def llm_decide_ambig(prev: Dict[str, Any], curr: Dict[str, Any], client) -> Tuple[str, str, float]:
    """Use LLMClient to judge an ambig boundary. Returns (decision, reason, confidence)."""
    from .json_utils import extract_json
    prompt = build_llm_boundary_prompt(prev, curr)
    try:
        resp = client.complete(
            os.environ.get("FRONTIS_BOUNDARY_MODEL", "claude-haiku-4-5-20251001"),
            prompt,
            max_tokens=128,
            system=LLM_BOUNDARY_SYSTEM,
            prompt_version=1,
            validate_json=True,
        )
        obj = extract_json(resp)
    except Exception as e:
        return "split", f"llm_error:{type(e).__name__}", 0.0
    is_cont = bool(obj.get("is_continuation"))
    conf = float(obj.get("confidence") or 0.5)
    reason = str(obj.get("reason") or "")[:30]
    return ("merge" if is_cont else "split", f"llm:{reason}", conf)


# ---------- segmentation main ----------

def _assemble_instances(turns: List[Dict[str, Any]],
                         decisions: List[Dict[str, Any]]
                         ) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Given an ORDERED list of turns and decisions[i] for boundary between
    turns[i] and turns[i+1], assemble instances. Pure local — no LLM."""
    turns = sorted(turns, key=lambda t: t["turn_idx"])
    instances: List[Dict[str, Any]] = []
    boundaries: List[Dict[str, Any]] = []

    cur_turns: List[Dict[str, Any]] = [turns[0]] if turns else []
    cur_idx = 0

    def flush():
        nonlocal cur_turns, cur_idx
        if not cur_turns:
            return
        first = cur_turns[0]; last = cur_turns[-1]
        tools = Counter()
        for t in cur_turns:
            for k, v in (t.get("tools_used") or {}).items():
                tools[k] += v

        def _merge_unique(field: str) -> List[str]:
            out: List[str] = []; seen: set = set()
            for t in cur_turns:
                for x in t.get(field) or []:
                    if x not in seen:
                        seen.add(x); out.append(x)
            return out

        input_files = _merge_unique("input_files")
        output_files = _merge_unique("output_files")
        final_output_files = _merge_unique("final_output_files")
        internal_artifacts = _merge_unique("internal_artifacts")

        urls: List[str] = []
        seen_u: set = set()
        for t in cur_turns:
            for u in t.get("fetched_urls") or []:
                if u not in seen_u:
                    seen_u.add(u); urls.append(u)

        n_calls = sum(t["n_tool_calls"] for t in cur_turns)
        n_errs = sum(t["n_errors"] for t in cur_turns)
        dur = 0.0
        if first.get("user_ts") and last.get("user_ts"):
            try:
                dur = (datetime.fromisoformat(last["user_ts"]) -
                       datetime.fromisoformat(first["user_ts"])).total_seconds()
            except Exception:
                pass
        instance_id = f"{first['trace_id']}_i{cur_idx:04d}"
        cur_idx += 1
        instances.append({
            "instance_id": instance_id,
            "trace_id": first["trace_id"],
            "session_id": first.get("session_id"),
            "user_id": first["user_id"],
            "user_kind": first.get("user_kind"),
            "display_name": first.get("display_name"),
            "n_turns": len(cur_turns),
            "turn_ids": [t["turn_id"] for t in cur_turns],
            "first_turn_idx": first["turn_idx"],
            "last_turn_idx": last["turn_idx"],
            "started_at": first.get("user_ts"),
            "ended_at": last.get("user_ts"),
            "duration_sec_user_only": dur,
            "user_texts": [t.get("user_text", "")[:2000] for t in cur_turns],
            "next_user_text": last.get("next_user_text"),
            "n_tool_calls": n_calls,
            "n_errors": n_errs,
            "tools_used": dict(tools),
            "artifacts": output_files,
            "input_files": input_files,
            "output_files": output_files,
            "final_output_files": final_output_files,
            "internal_artifacts": internal_artifacts,
            "fetched_urls": urls[:50],
            "final_text": last.get("final_text"),
            "final_text_msg_id": last.get("final_text_msg_id"),
        })
        cur_turns = []

    for i in range(1, len(turns)):
        d = decisions[i - 1]
        boundaries.append(d)
        if d["decision"] == "split":
            flush()
            cur_turns = [turns[i]]
        else:
            cur_turns.append(turns[i])
    flush()
    return instances, boundaries


def segment_one_trace(turns: List[Dict[str, Any]], llm_client=None) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Return (instances, boundaries) for one trace. Single-threaded within a
    trace because boundaries depend on prev state."""
    turns = sorted(turns, key=lambda t: t["turn_idx"])
    instances: List[Dict[str, Any]] = []
    boundaries: List[Dict[str, Any]] = []

    cur_turns: List[Dict[str, Any]] = []
    cur_idx = 0
    prev: Optional[Dict[str, Any]] = None

    def flush():
        nonlocal cur_turns, cur_idx
        if not cur_turns:
            return
        first = cur_turns[0]; last = cur_turns[-1]
        tools = Counter()
        for t in cur_turns:
            for k, v in (t.get("tools_used") or {}).items():
                tools[k] += v

        def _merge_unique(field: str) -> List[str]:
            out: List[str] = []; seen: set = set()
            for t in cur_turns:
                for x in t.get(field) or []:
                    if x not in seen:
                        seen.add(x); out.append(x)
            return out

        input_files = _merge_unique("input_files")
        output_files = _merge_unique("output_files")
        final_output_files = _merge_unique("final_output_files")
        internal_artifacts = _merge_unique("internal_artifacts")

        urls: List[str] = []
        seen_u: set = set()
        for t in cur_turns:
            for u in t.get("fetched_urls") or []:
                if u not in seen_u:
                    seen_u.add(u); urls.append(u)

        n_calls = sum(t["n_tool_calls"] for t in cur_turns)
        n_errs = sum(t["n_errors"] for t in cur_turns)
        dur = 0.0
        if first.get("user_ts") and last.get("user_ts"):
            try:
                dur = (datetime.fromisoformat(last["user_ts"]) -
                       datetime.fromisoformat(first["user_ts"])).total_seconds()
            except Exception:
                pass
        instance_id = f"{first['trace_id']}_i{cur_idx:04d}"
        cur_idx += 1
        instances.append({
            "instance_id": instance_id,
            "trace_id": first["trace_id"],
            "user_id": first["user_id"],
            "n_turns": len(cur_turns),
            "turn_ids": [t["turn_id"] for t in cur_turns],
            "first_turn_idx": first["turn_idx"],
            "last_turn_idx": last["turn_idx"],
            "started_at": first.get("user_ts"),
            "ended_at": last.get("user_ts"),
            "duration_sec_user_only": dur,
            "user_texts": [t.get("user_text", "")[:2000] for t in cur_turns],
            "next_user_text": last.get("next_user_text"),
            "n_tool_calls": n_calls,
            "n_errors": n_errs,
            "tools_used": dict(tools),
            "artifacts": output_files,                # legacy alias
            "input_files": input_files,
            "output_files": output_files,
            "final_output_files": final_output_files,
            "internal_artifacts": internal_artifacts,
            "fetched_urls": urls[:50],
            "final_text": last.get("final_text"),
            "final_text_msg_id": last.get("final_text_msg_id"),
        })
        cur_turns = []

    for t in turns:
        if prev is None:
            cur_turns.append(t)
            prev = t
            continue
        decision, reason = decide_boundary(prev, t)
        used_llm = False
        confidence = None
        if decision == "ambig":
            if llm_client is not None:
                d, r, conf = llm_decide_ambig(prev, t, llm_client)
                decision = d; reason = r; confidence = conf
                used_llm = True
            else:
                decision = "split"
                reason = "ambig-default-split"
        boundaries.append({
            "trace_id": t["trace_id"],
            "prev_turn_id": prev["turn_id"],
            "curr_turn_id": t["turn_id"],
            "gap_sec": gap_seconds(prev, t),
            "decision": decision,
            "reason": reason,
            "used_llm": used_llm,
            "llm_confidence": confidence,
        })
        if decision == "split":
            flush()
            cur_turns = [t]
        else:
            cur_turns.append(t)
        prev = t
    flush()
    return instances, boundaries


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--turns", default=str(DATA_DIR / "turns.jsonl"))
    ap.add_argument("--out", default=str(DATA_DIR / "task_instances.jsonl"))
    ap.add_argument("--out-boundaries", default=str(DATA_DIR / "boundaries.jsonl"))
    ap.add_argument("--use-llm", action="store_true",
                    help="resolve ambig boundaries with LLM (needs ANTHROPIC_API_KEY)")
    ap.add_argument("--workers", type=int, default=16,
                    help="GLOBAL LLM concurrency for ambig pairs (cross-trace parallel)")
    ap.add_argument("--max-cost-usd", type=float, default=80.0,
                    help="hard cost cap for LLM boundary calls")
    ap.add_argument("--user-kind", default="all",
                    help="filter user_kind: 'private' / 'group' / 'system' / 'private,group' / 'all'")
    args = ap.parse_args()

    turns = read_jsonl(Path(args.turns))
    log.info(f"loaded {len(turns)} turns")

    # ----- filter by user_kind -----
    if args.user_kind != "all":
        kinds = set(args.user_kind.split(","))
        before = len(turns)
        turns = [t for t in turns if t.get("user_kind") in kinds]
        log.info(f"user_kind filter '{args.user_kind}': {before} → {len(turns)} turns")

    llm_client = None
    if args.use_llm:
        raise RuntimeError("LLM boundary segmentation is not part of the self-contained construction package")

    by_trace: Dict[str, List[Dict[str, Any]]] = {}
    for t in turns:
        by_trace.setdefault(t["trace_id"], []).append(t)
    for tid in by_trace:
        by_trace[tid].sort(key=lambda t: t["turn_idx"])
    log.info(f"segmenting {len(by_trace)} traces (3-pass: rules → parallel LLM → assemble)")

    # ----- Pass 1: rules-only on every adjacent pair -----
    # Build trace_id -> list of "decision dicts" indexed by pair-idx.
    # If decision is "ambig", it'll be filled later by Pass 2.
    pass1: Dict[str, List[Dict[str, Any]]] = {}
    ambig_jobs: List[Tuple[str, int, Dict[str, Any], Dict[str, Any]]] = []
    n_rules_split = n_rules_merge = n_ambig = 0
    for tid, lst in by_trace.items():
        decisions: List[Dict[str, Any]] = []
        for i in range(1, len(lst)):
            prev, curr = lst[i - 1], lst[i]
            d, r = decide_boundary(prev, curr)
            base = {
                "trace_id": tid,
                "prev_turn_id": prev["turn_id"],
                "curr_turn_id": curr["turn_id"],
                "gap_sec": gap_seconds(prev, curr),
                "decision": d,
                "reason": r,
                "used_llm": False,
                "llm_confidence": None,
            }
            if d == "ambig":
                ambig_jobs.append((tid, i - 1, prev, curr))
                n_ambig += 1
            elif d == "split":
                n_rules_split += 1
            else:
                n_rules_merge += 1
            decisions.append(base)
        pass1[tid] = decisions
    log.info(f"pass-1 (rules): split={n_rules_split} merge={n_rules_merge} ambig={n_ambig}")

    # ----- Pass 2: globally parallel LLM judge for ambig pairs -----
    if llm_client is not None and ambig_jobs:
        log.info(f"pass-2 (LLM): {len(ambig_jobs)} ambig pairs, concurrency={args.workers}")
        n_done = 0
        progress_every = max(50, len(ambig_jobs) // 40)
        with ThreadPoolExecutor(max_workers=args.workers) as ex:
            futs = {
                ex.submit(llm_decide_ambig, prev, curr, llm_client): (tid, idx)
                for (tid, idx, prev, curr) in ambig_jobs
            }
            for fut in as_completed(futs):
                tid, idx = futs[fut]
                try:
                    d, r, conf = fut.result()
                except Exception as e:
                    d, r, conf = "split", f"llm_error:{type(e).__name__}", 0.0
                pass1[tid][idx]["decision"] = d
                pass1[tid][idx]["reason"] = r
                pass1[tid][idx]["used_llm"] = True
                pass1[tid][idx]["llm_confidence"] = conf
                n_done += 1
                if n_done % progress_every == 0 or n_done == len(ambig_jobs):
                    stats = llm_client.cost.stats()
                    log.info(f"  LLM done {n_done}/{len(ambig_jobs)}  "
                             f"cost=${stats['cost_usd']:.2f}  cache_hits={stats['cache_hits']}")
        log.info(f"pass-2 final cost: {llm_client.cost.stats()}")
    elif ambig_jobs:
        log.info(f"no LLM client; defaulting {len(ambig_jobs)} ambig to split")
        for (tid, idx, _, _) in ambig_jobs:
            pass1[tid][idx]["decision"] = "split"
            pass1[tid][idx]["reason"] = "ambig-default-split"

    # ----- Pass 3: assemble instances per trace (pure local) -----
    all_instances: List[Dict[str, Any]] = []
    all_bounds: List[Dict[str, Any]] = []
    for tid, lst in by_trace.items():
        decisions = pass1[tid]
        ins, bnds = _assemble_instances(lst, decisions)
        all_instances.extend(ins); all_bounds.extend(bnds)
    log.info(f"pass-3 (assemble): {len(all_instances)} instances")

    decisions = Counter(b["decision"] for b in all_bounds)
    reasons = Counter(b["reason"][:35] for b in all_bounds)
    llm_used = sum(1 for b in all_bounds if b.get("used_llm"))
    log.info(f"boundaries: {dict(decisions)}")
    log.info(f"  top reasons: {dict(reasons.most_common(10))}")
    log.info(f"  llm decisions used : {llm_used}")
    if llm_client:
        log.info(f"  llm cost stats: {llm_client.cost.stats()}")

    nt = Counter(min(i["n_turns"], 10) for i in all_instances)
    log.info(f"instance n_turns dist (capped at 10): {dict(sorted(nt.items()))}")

    write_jsonl(all_instances, Path(args.out))
    write_jsonl(all_bounds, Path(args.out_boundaries))
    log.info(f"wrote {len(all_instances)} instances -> {args.out}")
    log.info(f"wrote {len(all_bounds)} boundaries -> {args.out_boundaries}")


if __name__ == "__main__":
    main()
