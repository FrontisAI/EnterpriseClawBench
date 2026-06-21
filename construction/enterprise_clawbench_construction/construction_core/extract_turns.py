"""Stage 1 — TurnUnit extraction (deterministic).

Reads raw/*.json traces and produces:
    data/turns.jsonl       one row per (user message + assistant trajectory)
    data/steps.jsonl       one row per individual tool step (for downstream profiling)

A TurnUnit is the atom of analysis:
    1 user message + every assistant message that follows it until the next user message.

We DO NOT attempt to merge consecutive user messages into tasks here — that is stage 02.
"""
from __future__ import annotations

import argparse
import json
import hashlib
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# state import is local to keep test-import simple

from .pipeline_common import (
    DATA_DIR,
    DEFAULT_RAW_DIR,
    canonical_tool_name,
    get_logger,
    iter_raw_traces,
    load_trace,
    parse_ts,
    strip_user_prefix,
    write_jsonl,
)
from .io_paths import (
    extract_attachments,
    find_inline_input_paths,
    find_inline_output_paths,
    split_artifacts,
    is_user_visible_output_path,
)

log = get_logger("extract_turns")


# ---------------------------------------------------------------------------
# core
# ---------------------------------------------------------------------------

def _pair_tool_steps(messages: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Pair (assistant, tool_call) with (assistant, tool_result) by tool_call_id+round.

    Multiple results for the same (id, round) are deduped — we keep the LAST one
    (matches stream-final semantics).
    Unmatched calls keep `result=None`. Unmatched results are kept as orphan steps.
    """
    calls: Dict[Tuple[str, int], Dict[str, Any]] = {}
    last_result: Dict[Tuple[str, int], Dict[str, Any]] = {}
    order: List[Tuple[str, Tuple[str, int]]] = []  # (kind, key) preserving order

    for m in messages:
        if m.get("role") != "assistant":
            continue
        if m.get("type") not in ("tool_call", "tool_result"):
            continue
        p = m.get("payload") or {}
        tcid = p.get("tool_call_id")
        rnd = p.get("round")
        if rnd is None:
            rnd = 0
        if not tcid:
            continue
        try:
            key = (tcid, int(rnd))
        except (TypeError, ValueError):
            key = (tcid, 0)
        if m["type"] == "tool_call":
            if key not in calls:
                calls[key] = m
                order.append(("call", key))
        else:  # tool_result
            last_result[key] = m  # overwrite -> keep last
            if ("result", key) not in order:
                order.append(("result", key))

    steps: List[Dict[str, Any]] = []
    seen_call: set = set()
    seen_result: set = set()

    for kind, key in order:
        if kind == "call" and key not in seen_call:
            call_m = calls.get(key)
            res_m = last_result.get(key)
            steps.append(_make_step(call_m, res_m))
            seen_call.add(key)
            if res_m is not None:
                seen_result.add(key)
        elif kind == "result" and key not in seen_result and key not in calls:
            # orphan result
            steps.append(_make_step(None, last_result.get(key)))
            seen_result.add(key)
    return steps


def _make_step(call_m: Optional[Dict[str, Any]], res_m: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    cp = (call_m or {}).get("payload") or {}
    rp = (res_m or {}).get("payload") or {}
    raw_name = cp.get("name") or rp.get("name")
    name = canonical_tool_name(raw_name)
    rnd_raw = cp.get("round", rp.get("round", 0))
    try:
        rnd_int = int(rnd_raw) if rnd_raw is not None else 0
    except (TypeError, ValueError):
        rnd_int = 0
    return {
        "tool_call_id": cp.get("tool_call_id") or rp.get("tool_call_id"),
        "round": rnd_int,
        "name": name,
        "raw_name": raw_name,
        "name_was_typo": (raw_name != name) and raw_name is not None,
        "args": cp.get("arguments"),
        "output": rp.get("output"),
        "status": rp.get("status"),
        "is_error": bool((res_m or {}).get("is_error") or (call_m or {}).get("is_error")),
        "call_ts": (call_m or {}).get("created_at"),
        "result_ts": (res_m or {}).get("created_at"),
        "missing_call": call_m is None,
        "missing_result": res_m is None,
        "call_msg_id": (call_m or {}).get("message_id"),
        "result_msg_id": (res_m or {}).get("message_id"),
    }


def _extract_artifacts(steps: List[Dict[str, Any]]) -> List[str]:
    """Raw file paths touched via write_file / edit_file (no classification yet)."""
    out: List[str] = []
    for s in steps:
        if s["name"] not in ("write_file", "edit_file"):
            continue
        args = s.get("args") or {}
        for k in ("file_path", "path", "filename", "target_file", "name"):
            v = args.get(k)
            if isinstance(v, str) and v:
                out.append(v)
                break
    seen = set()
    uniq = []
    for x in out:
        if x not in seen:
            seen.add(x)
            uniq.append(x)
    return uniq


def _extract_read_paths(steps: List[Dict[str, Any]]) -> List[str]:
    """Files the agent READ — useful for input fixture inference."""
    out: List[str] = []
    for s in steps:
        if s["name"] != "read_file":
            continue
        args = s.get("args") or {}
        for k in ("file_path", "path", "filename", "target_file"):
            v = args.get(k)
            if isinstance(v, str) and v:
                out.append(v)
                break
    seen = set()
    uniq = []
    for x in out:
        if x not in seen:
            seen.add(x)
            uniq.append(x)
    return uniq


def _final_output_files(output_files: List[str], read_paths: List[str]) -> List[str]:
    """Pick the user-deliverable subset of all output_files.

    Rules:
      - Anything under /root/outputs/ or outputs/ is considered a deliverable.
      - Other user-visible paths (.md/.html/.docx) that the agent only READ
        without WRITING are excluded.
    """
    from .io_paths import is_user_visible_output_path
    read_set = set(read_paths)
    out: List[str] = []
    for p in output_files:
        if not p:
            continue
        if p.startswith("/root/outputs/") or p.startswith("outputs/") or "/outputs/" in p:
            out.append(p); continue
        if p in read_set:
            # only-read path → not a deliverable
            continue
        if is_user_visible_output_path(p):
            out.append(p)
    # de-dup preserving order
    seen = set(); uniq = []
    for p in out:
        if p not in seen:
            seen.add(p); uniq.append(p)
    return uniq


def _extract_urls(steps: List[Dict[str, Any]]) -> List[str]:
    out: List[str] = []
    for s in steps:
        if s["name"] not in ("fetch_url", "http_request"):
            continue
        args = s.get("args") or {}
        for k in ("url", "endpoint"):
            v = args.get(k)
            if isinstance(v, str) and v:
                out.append(v)
                break
    seen = set()
    uniq = []
    for x in out:
        if x not in seen:
            seen.add(x)
            uniq.append(x)
    return uniq


def split_into_turns(trace: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Walk messages; each user message starts a turn. Group following assistant
    messages until the next user message (regardless of type)."""
    msgs = trace.get("messages", [])
    trace_id = trace.get("trace_id")
    session_id = trace.get("session_id") or trace_id

    user = trace.get("user") or {}
    user_id = user.get("user_id") or user.get("id") or session_id or "unknown"
    user_kind = user.get("kind") or user.get("user_kind") or "unknown"
    display_name = user.get("display_name") or user.get("preferred_username") or user.get("name") or str(user_id)

    started_at = parse_ts(trace.get("started_at"))

    turns: List[Dict[str, Any]] = []
    current_user_idx: Optional[int] = None
    buffer: List[Dict[str, Any]] = []
    user_turn_count = 0

    def flush():
        nonlocal buffer, user_turn_count
        if current_user_idx is None:
            return
        u = msgs[current_user_idx]
        turn_idx = user_turn_count
        user_turn_count += 1
        steps = _pair_tool_steps(buffer)
        # final assistant text = last assistant message of type=text in buffer
        final_text: Optional[str] = None
        final_text_msg_id: Optional[str] = None
        for m in reversed(buffer):
            if m.get("role") == "assistant" and m.get("type") == "text" and m.get("content"):
                final_text = m["content"]
                final_text_msg_id = m.get("message_id")
                break

        # tools_used histogram
        tu: Counter = Counter()
        n_errors = 0
        for s in steps:
            if s["name"]:
                tu[s["name"]] += 1
            if s["is_error"]:
                n_errors += 1

        user_ts = parse_ts(u.get("created_at"))
        # buffer ends at last assistant message ts
        end_ts = None
        for m in reversed(buffer):
            ts = parse_ts(m.get("created_at"))
            if ts is not None:
                end_ts = ts
                break
        duration_sec: Optional[float] = None
        if user_ts is not None and end_ts is not None:
            duration_sec = max(0.0, (end_ts - user_ts).total_seconds())

        ts_offset = None
        if started_at is not None and user_ts is not None:
            ts_offset = (user_ts - started_at).total_seconds()

        # ----- IO file model -----
        user_text_clean = strip_user_prefix(u.get("content"))
        attach_paths = extract_attachments(user_text_clean)
        inline_in = find_inline_input_paths(user_text_clean)
        # also walk final_text for trailing path mentions
        inline_out_user = find_inline_output_paths(user_text_clean)
        inline_out_final = find_inline_output_paths(final_text or "")
        inline_in_final = find_inline_input_paths(final_text or "")
        # raw artifacts touched via tools
        raw_artifacts = _extract_artifacts(steps)
        read_paths = _extract_read_paths(steps)
        # classify
        uv_artifacts, internal_artifacts = split_artifacts(raw_artifacts)
        # input_files: attachments + inline /root/inputs/ + reads of /root/inputs/ paths
        input_files: List[str] = []
        seen_in = set()
        for p in attach_paths + inline_in + inline_in_final + [
                p for p in read_paths if p.startswith("/root/inputs/") or p.startswith("inputs/")]:
            if p and p not in seen_in:
                input_files.append(p); seen_in.add(p)
        # output_files: user-visible artifacts + inline /root/outputs/ refs
        output_files: List[str] = []
        seen_out = set()
        for p in uv_artifacts + inline_out_user + inline_out_final:
            if p and p not in seen_out:
                output_files.append(p); seen_out.add(p)
        final_outputs = _final_output_files(output_files, read_paths)

        turn_id = f"{trace_id}_t{turn_idx:04d}"
        turns.append({
            "turn_id": turn_id,
            "trace_id": trace_id,
            "session_id": session_id,
            "user_id": user_id,
            "user_kind": user_kind,
            "display_name": display_name,
            "turn_idx": turn_idx,
            "user_msg_id": u.get("message_id"),
            "user_text": user_text_clean,
            "user_text_raw": u.get("content"),
            "user_ts": user_ts.isoformat() if user_ts else None,
            "ts_offset_sec": ts_offset,
            "duration_sec": duration_sec,
            "n_assistant_msgs": len(buffer),
            "n_tool_calls": sum(tu.values()),
            "n_errors": n_errors,
            "tools_used": dict(tu),
            # legacy field, retained for backward compat — DEPRECATED, use output_files
            "artifacts": output_files,
            "input_files": input_files,
            "output_files": output_files,
            "final_output_files": final_outputs,
            "internal_artifacts": internal_artifacts,
            "fetched_urls": _extract_urls(steps)[:50],
            "final_text": final_text,
            "final_text_msg_id": final_text_msg_id,
            "step_ids": [s["call_msg_id"] or s["result_msg_id"] for s in steps],
        })
        buffer = []

    for i, m in enumerate(msgs):
        role = m.get("role")
        if role == "user":
            flush()
            current_user_idx = i
            buffer = []
        else:
            buffer.append(m)
    flush()

    # second pass: attach next_user_text
    for i, t in enumerate(turns):
        if i + 1 < len(turns):
            t["next_user_text"] = turns[i + 1]["user_text"][:1000]
        else:
            t["next_user_text"] = None
    return turns


def steps_for_jsonl(trace: Dict[str, Any], turns: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Re-pair across the whole trace and tag each step with its turn_id (for analysis)."""
    msgs = trace.get("messages", [])
    trace_id = trace.get("trace_id")
    user_id = (trace.get("user") or {}).get("preferred_username") or "unknown"

    # build msg_id -> turn_id index
    msg_to_turn: Dict[str, str] = {}
    for t in turns:
        for sid in t["step_ids"]:
            if sid:
                msg_to_turn[sid] = t["turn_id"]

    all_steps = _pair_tool_steps(msgs)
    out = []
    for s in all_steps:
        sid = s["call_msg_id"] or s["result_msg_id"]
        s2 = dict(s)
        s2["trace_id"] = trace_id
        s2["user_id"] = user_id
        s2["turn_id"] = msg_to_turn.get(sid)
        # Truncate large fields for storage; keep a length marker.
        out_str = s2.get("output")
        if isinstance(out_str, str) and len(out_str) > 4000:
            s2["output"] = out_str[:4000]
            s2["output_truncated"] = True
            s2["output_full_len"] = len(out_str)
        return_args = s2.get("args")
        if isinstance(return_args, dict):
            # keep as is; arg payloads are usually small
            pass
        out.append(s2)
    return out


# ---------------------------------------------------------------------------
# entry point
# ---------------------------------------------------------------------------

def _process_trace(path: Path, incremental: bool) -> Tuple[Optional[List[Dict[str, Any]]],
                                                              Optional[List[Dict[str, Any]]],
                                                              str, str, bool]:
    """Process one trace file. Returns (turns, steps, trace_id, msg_hash, was_skipped)."""
    log.info(f"loading {path.name} ({path.stat().st_size/1024/1024:.1f} MB)")
    trace = load_trace(path)
    msgs = trace.get("messages", [])
    trace_id = trace.get("trace_id") or path.stem
    h = hashlib.sha256(json.dumps(msgs, ensure_ascii=False, sort_keys=True, default=str).encode("utf-8")).hexdigest()[:16]

    if incremental:
        log.warning("incremental mode is not supported in the self-contained construction package")

    turns = split_into_turns(trace)
    steps = steps_for_jsonl(trace, turns)
    log.info(
        f"  trace_id={trace_id} user={(trace.get('user') or {}).get('preferred_username')} "
        f"messages={len(msgs)} turns={len(turns)} steps={len(steps)} hash={h}"
    )
    return turns, steps, trace_id, h, False


def main() -> None:
    from concurrent.futures import ThreadPoolExecutor, as_completed
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw-dir", default=str(DEFAULT_RAW_DIR))
    ap.add_argument("--out-turns", default=str(DATA_DIR / "turns.jsonl"))
    ap.add_argument("--out-steps", default=str(DATA_DIR / "steps.jsonl"))
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--incremental", action="store_true",
                    help="skip traces whose messages hash didn't change")
    args = ap.parse_args()

    raw_dir = Path(args.raw_dir)
    out_turns = Path(args.out_turns)
    out_steps = Path(args.out_steps)

    log.info(f"reading from {raw_dir}; workers={args.workers}; incremental={args.incremental}")
    all_turns: List[Dict[str, Any]] = []
    all_steps: List[Dict[str, Any]] = []

    paths = list(iter_raw_traces(raw_dir))
    log.info(f"found {len(paths)} trace files")

    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(_process_trace, p, args.incremental): p for p in paths}
        skipped: List[str] = []
        existing_turn_ids: set = set()
        existing_step_ids: set = set()

        # if incremental, load existing outputs to merge with non-skipped ones
        if args.incremental and out_turns.exists():
            existing_turns = read_jsonl(out_turns)
            existing_steps = read_jsonl(out_steps) if out_steps.exists() else []
            log.info(f"incremental: loaded {len(existing_turns)} prior turns, "
                     f"{len(existing_steps)} prior steps")
        else:
            existing_turns = []
            existing_steps = []

        # collect rerun results
        rerun_trace_ids: set = set()
        for fut in as_completed(futs):
            p = futs[fut]
            try:
                turns, steps, trace_id, h, was_skipped = fut.result()
            except Exception as e:
                log.warning(f"trace {p.name} failed: {e!r}")
                continue
            if was_skipped:
                skipped.append(trace_id)
                continue
            rerun_trace_ids.add(trace_id)
            all_turns.extend(turns or [])
            all_steps.extend(steps or [])

        # if incremental, keep prior rows for traces NOT in rerun set
        if args.incremental:
            for r in existing_turns:
                if r.get("trace_id") not in rerun_trace_ids:
                    all_turns.append(r)
            for r in existing_steps:
                if r.get("trace_id") not in rerun_trace_ids:
                    all_steps.append(r)

    n1 = write_jsonl(all_turns, out_turns)
    n2 = write_jsonl(all_steps, out_steps)
    log.info(f"wrote turns -> {out_turns} ({n1} rows)")
    log.info(f"wrote steps -> {out_steps} ({n2} rows)")
    if args.incremental and skipped:
        log.info(f"  skipped {len(skipped)} unchanged traces")


if __name__ == "__main__":
    main()
