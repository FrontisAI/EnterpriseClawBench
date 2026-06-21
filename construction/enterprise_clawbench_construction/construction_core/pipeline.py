#!/usr/bin/env python3
"""File-based instance cleaning pipeline."""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import json
import os
import re
import threading
import time
from collections import Counter, defaultdict
from copy import deepcopy
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable
import urllib.error
import urllib.request
from urllib.parse import urlparse
from zoneinfo import ZoneInfo

import httpx


CONSTRUCTION_ROOT = Path(__file__).resolve().parents[2]

from .fixture_resolver import resolve_instance_fixtures
from .taxonomy import BIG_CLASS_DEFINITIONS, normalize_llm_result
from .json_utils import extract_json


DEFAULT_INSTANCES = CONSTRUCTION_ROOT / "construction_runs" / "input" / "task_instances.jsonl"
DEFAULT_RAW_ROOT = Path("../raw_session_example")
DEFAULT_OUT_DIR = CONSTRUCTION_ROOT / "construction_runs" / "mechanical_work"
LOCAL_TZ = ZoneInfo("Asia/Shanghai")
UTC = dt.timezone.utc
SELF_CONTAIN_USER_MESSAGES_CHAR_BUDGET = 5000

URL_END_CHARS = r"\s\"'<>）)】\]，。；：、,;：，"
URL_RE = re.compile(rf"https?://[^{URL_END_CHARS}]+", re.I)
REDACTED_URL_RE = re.compile(rf"https?://[^{URL_END_CHARS}]*?\[redacted[^\]]*\][^{URL_END_CHARS}]*", re.I)
REDACTED_MARKER_RE = re.compile(r"\[redacted[^\]]*\]", re.I)
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(?<!\d)(?:\+?\d[\d\s\-()]{6,}\d)(?!\d)")
HIGH_CONFIDENCE_REDACTION_STATUSES = {"restored_host_unique", "restored_by_context"}
TASK_SOURCE_REDACTION_PREFIXES = ("user_messages", "fixtures")


@dataclass(frozen=True)
class RedactionCandidate:
    value: str
    source: str
    timestamp: float | None
    kind: str
    source_text: str = ""


def now_iso() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def iter_jsonl(path: Path) -> Iterable[dict[str, Any]]:
    with path.open(encoding="utf-8") as f:
        for line in f:
            if line.strip():
                yield json.loads(line)


def write_jsonl(path: Path, rows: Iterable[dict[str, Any]]) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            n += 1
    return n


def append_jsonl(path: Path, row: dict[str, Any], lock: threading.Lock) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with lock:
        with path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def write_json(path: Path, obj: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_by_id(path: Path) -> dict[str, dict[str, Any]]:
    return {str(row.get("instance_id")): row for row in iter_jsonl(path) if row.get("instance_id")}


def merge_cleaning(row: dict[str, Any], key: str, value: dict[str, Any]) -> dict[str, Any]:
    out = deepcopy(row)
    cleaning = dict(out.get("cleaning") or {})
    cleaning[key] = value
    out["cleaning"] = cleaning
    return out


def iter_strings(obj: Any, *, skip_keys: set[str] | None = None) -> Iterable[str]:
    skip_keys = skip_keys or set()
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, list):
        for item in obj:
            yield from iter_strings(item, skip_keys=skip_keys)
    elif isinstance(obj, dict):
        for key, value in obj.items():
            if key in skip_keys:
                continue
            yield from iter_strings(value, skip_keys=skip_keys)


def strip_url_tail(url: str) -> str:
    return str(url or "").strip().rstrip(".,;:，。；：、*")


def extract_urls(text: str) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for raw in URL_RE.findall(str(text or "")):
        url = strip_url_tail(raw)
        if url and url not in seen:
            seen.add(url)
            out.append(url)
    return out


def extract_instance_urls(instance: dict[str, Any]) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for text in iter_strings(instance, skip_keys={"cleaning"}):
        for url in extract_urls(text):
            if url not in seen:
                seen.add(url)
                out.append(url)
    return out


def url_host(url: str) -> str:
    try:
        parsed = urlparse(url)
        return (parsed.hostname or parsed.netloc or "").lower()
    except Exception:
        return ""


def is_public_url_candidate(url: str) -> bool:
    try:
        parsed = urlparse(url)
    except Exception:
        return False
    host = (parsed.hostname or "").lower()
    if not host or "." not in host:
        return False
    if host == "localhost" or host.startswith(("127.", "10.", "172.16.", "192.168.")):
        return False
    lowered = url.lower()
    secret_markers = ("github_pat_", "access_token", "api_key", "apikey", "token=", "password=", "secret=")
    return "[redacted" not in lowered and not any(marker in lowered for marker in secret_markers)


def has_redaction_marker(obj: Any) -> bool:
    return any(REDACTED_MARKER_RE.search(text) for text in iter_strings(obj, skip_keys={"cleaning"}))


def effective_user_text(instance: dict[str, Any]) -> str:
    messages = instance.get("user_messages") or []
    if isinstance(messages, list):
        text = "".join(str(item or "") for item in messages)
    else:
        text = str(messages or "")
    return re.sub(r"\s+", "", text)


def effective_user_chars(instance: dict[str, Any]) -> int:
    return len(effective_user_text(instance))


def resolve_length_status(instance: dict[str, Any], min_user_chars: int) -> str:
    return "passed" if effective_user_chars(instance) >= min_user_chars else "rejected"


def parse_instance_time(value: Any) -> float | None:
    if not value:
        return None
    text = str(value)
    try:
        parsed = dt.datetime.fromisoformat(text)
    except ValueError:
        for fmt in ("%Y-%m-%d %H:%M:%S", "%Y/%m/%d %H:%M:%S"):
            try:
                parsed = dt.datetime.strptime(text[:19], fmt)
                break
            except ValueError:
                parsed = None
        if parsed is None:
            return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=LOCAL_TZ)
    return parsed.astimezone(UTC).timestamp()


def parse_raw_source_time(source: str) -> float | None:
    match = re.search(r":ts=([0-9.]+)", source)
    if not match:
        return None
    try:
        return float(match.group(1))
    except ValueError:
        return None


def normalize_for_context(text: str) -> str:
    text = str(text or "").lower()
    text = re.sub(r"https?://[^\s，。；：、,;<>\"'）)】\]]+", "<url>", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[\s\t\r\n]+", "", text)
    text = re.sub(r"[，。；：、,;:!！?？\"'“”‘’（）()\[\]【】<>《》*`_~|/\\-]+", "", text)
    return text


def fuzzy_context_candidate(
    value: str,
    redacted_value: str,
    candidates: list[RedactionCandidate],
    *,
    context_chars: int = 80,
) -> RedactionCandidate | None:
    if not candidates:
        return None
    if redacted_value.startswith(("http://", "https://")):
        host = url_host(redacted_value)
        host_matches = [candidate for candidate in candidates if url_host(candidate.value) == host]
        if len({candidate.value for candidate in host_matches}) == 1:
            return host_matches[0]
    idx = value.find(redacted_value)
    if idx < 0:
        return None
    prefix = normalize_for_context(value[max(0, idx - context_chars):idx])
    suffix = normalize_for_context(value[idx + len(redacted_value):idx + len(redacted_value) + context_chars])
    if not prefix and not suffix:
        return None
    scored: list[tuple[int, RedactionCandidate]] = []
    for candidate in candidates:
        source_norm = normalize_for_context(candidate.source_text or "")
        score = 0
        if prefix and prefix[-20:] in source_norm:
            score += 1
        if suffix and suffix[:20] in source_norm:
            score += 1
        if score:
            scored.append((score, candidate))
    if not scored:
        return None
    scored.sort(key=lambda item: (-item[0], item[1].source))
    best_score = scored[0][0]
    best = [candidate for score, candidate in scored if score == best_score]
    if len({candidate.value for candidate in best}) == 1:
        return best[0]
    return None


def candidate_sources(candidates: list[RedactionCandidate], limit: int = 20) -> list[dict[str, Any]]:
    out = []
    for candidate in candidates[:limit]:
        out.append(
            {
                "source": candidate.source,
                "timestamp": candidate.timestamp,
                "kind": candidate.kind,
                "candidate": candidate.value,
                "source_preview": " ".join(candidate.source_text.split())[:240],
            }
        )
    return out


def source_session_id(instance: dict[str, Any]) -> str:
    source = instance.get("source") or {}
    return str(source.get("session_id") or str(instance.get("instance_id") or "").split("_", 1)[0])


def source_target_ts(instance: dict[str, Any]) -> float | None:
    source = instance.get("source") or {}
    for key in ("first_user_ts", "started_at", "created_at"):
        ts = parse_instance_time(source.get(key))
        if ts is not None:
            return ts
    return None


def raw_user_texts(raw_session_dir: Path) -> list[tuple[str, str, float | None]]:
    texts: list[tuple[str, str, float | None]] = []
    messages_path = raw_session_dir / "messages.json"
    if messages_path.exists():
        try:
            obj = json.loads(messages_path.read_text(encoding="utf-8", errors="replace"))
            for idx, msg in enumerate(obj.get("messages") or []):
                if msg.get("role") != "user":
                    continue
                content = msg.get("content")
                source = f"messages.json:{idx}:role=user"
                if isinstance(content, str):
                    texts.append((source, content, None))
                elif content is not None:
                    for text in iter_strings(content):
                        texts.append((source, text, None))
        except Exception:
            texts.append(("messages.json:raw", messages_path.read_text(encoding="utf-8", errors="replace"), None))
    history_path = raw_session_dir / "history.jsonl"
    if history_path.exists():
        for idx, line in enumerate(history_path.read_text(encoding="utf-8", errors="replace").splitlines()):
            if not line.strip():
                continue
            try:
                obj = json.loads(line)
            except Exception:
                continue
            if obj.get("type") != "message" or obj.get("role") != "user":
                continue
            raw_ts = obj.get("ts")
            try:
                ts = float(raw_ts) if raw_ts is not None else None
            except Exception:
                ts = None
            source = f"history.jsonl:{idx}"
            if ts is not None:
                source = f"{source}:ts={ts}"
            content = obj.get("content")
            if isinstance(content, str):
                texts.append((f"{source}:role=user", content, ts))
            elif content is not None:
                for text in iter_strings(content):
                    texts.append((f"{source}:role=user", text, ts))
    return texts


def load_redaction_candidates(raw_session_dir: Path) -> list[RedactionCandidate]:
    out: list[RedactionCandidate] = []
    for source, text, timestamp in raw_user_texts(raw_session_dir):
        for url in extract_urls(text):
            if is_public_url_candidate(url):
                out.append(RedactionCandidate(url, source, timestamp, "url", text))
        for email in EMAIL_RE.findall(text):
            out.append(RedactionCandidate(email, source, timestamp, "email", text))
        for phone in PHONE_RE.findall(text):
            normalized = re.sub(r"\s+", "", phone.strip())
            if len(re.sub(r"\D", "", normalized)) >= 7:
                out.append(RedactionCandidate(normalized, source, timestamp, "phone", text))
    inputs_dir = raw_session_dir / "inputs"
    if inputs_dir.exists():
        for path in sorted(inputs_dir.rglob("*")):
            if path.is_file():
                rel = str(path.relative_to(raw_session_dir))
                out.append(RedactionCandidate(rel, f"raw_file:{rel}", None, "path", rel))
                out.append(RedactionCandidate(str(path), f"raw_file:{rel}", None, "path", rel))
    return out


def redacted_segments(value: str) -> list[str]:
    segments = []
    for match in REDACTED_URL_RE.finditer(value):
        segments.append(strip_url_tail(match.group(0)))
    covered = set(segments)
    for match in REDACTED_MARKER_RE.finditer(value):
        marker = match.group(0)
        if any(marker in segment for segment in covered):
            continue
        segments.append(marker)
    return segments


def filter_candidates(segment: str, candidates: list[RedactionCandidate]) -> list[RedactionCandidate]:
    if segment.startswith(("http://", "https://")):
        host = url_host(segment)
        return [candidate for candidate in candidates if candidate.kind == "url" and url_host(candidate.value) == host]
    lowered = segment.lower()
    if "phone" in lowered:
        return [candidate for candidate in candidates if candidate.kind == "phone"]
    if "email" in lowered or "mail" in lowered:
        return [candidate for candidate in candidates if candidate.kind == "email"]
    if "path" in lowered or "/" in segment:
        return [candidate for candidate in candidates if candidate.kind == "path"]
    return [candidate for candidate in candidates if candidate.kind in {"email", "phone", "path"}]


def nearest_candidates(candidates: list[RedactionCandidate], target_ts: float | None) -> list[RedactionCandidate]:
    unique: dict[str, RedactionCandidate] = {}
    for candidate in candidates:
        unique.setdefault(candidate.value, candidate)
    values = list(unique.values())
    if target_ts is None:
        return values
    values.sort(key=lambda candidate: abs((candidate.timestamp if candidate.timestamp is not None else target_ts + 10**9) - target_ts))
    return values


def restore_string(
    value: str,
    candidates: list[RedactionCandidate],
    target_ts: float | None,
    field_path: str,
) -> tuple[str, list[dict[str, Any]]]:
    out = value
    replacements: list[dict[str, Any]] = []
    for segment in redacted_segments(value):
        relevant = filter_candidates(segment, candidates)
        restored: RedactionCandidate | None = None
        status = "unresolved"
        ambiguous = False
        confidence = "none"
        match_strategy = "none"

        if segment.startswith(("http://", "https://")):
            unique_values = {candidate.value for candidate in relevant}
            if len(unique_values) == 1:
                restored = relevant[0]
                status = "restored_host_unique"
                confidence = "high"
                match_strategy = "host_unique"

        if restored is None:
            restored = fuzzy_context_candidate(out, segment, relevant)
            if restored is not None:
                status = "restored_by_context"
                confidence = "high"
                match_strategy = "fuzzy_context"

        ordered_candidates = nearest_candidates(relevant, target_ts)
        if restored is None and ordered_candidates:
            restored = ordered_candidates[0]
            status = "ambiguous_restored_by_time"
            ambiguous = True
            confidence = "low"
            match_strategy = "nearest_time_or_session"

        if restored is not None:
            out = out.replace(segment, restored.value, 1)

        replacements.append(
            {
                "field_path": field_path,
                "redacted_value": segment,
                "restored_value": restored.value if restored else None,
                "status": status,
                "confidence": confidence,
                "ambiguous": ambiguous,
                "match_strategy": match_strategy,
                "raw_sources": candidate_sources([restored], 1) if restored else [],
                "candidate_sources": candidate_sources(ordered_candidates if ordered_candidates else relevant),
            }
        )
    return out, replacements


def restore_object(
    obj: Any,
    candidates: list[RedactionCandidate],
    target_ts: float | None,
    path: str = "",
) -> tuple[Any, list[dict[str, Any]]]:
    if isinstance(obj, str):
        if not REDACTED_MARKER_RE.search(obj):
            return obj, []
        return restore_string(obj, candidates, target_ts, path)
    if isinstance(obj, list):
        out = []
        replacements: list[dict[str, Any]] = []
        for idx, item in enumerate(obj):
            restored, reps = restore_object(item, candidates, target_ts, f"{path}[{idx}]")
            out.append(restored)
            replacements.extend(reps)
        return out, replacements
    if isinstance(obj, dict):
        out = {}
        replacements = []
        for key, value in obj.items():
            child = f"{path}.{key}" if path else str(key)
            restored, reps = restore_object(value, candidates, target_ts, child)
            out[key] = restored
            replacements.extend(reps)
        return out, replacements
    return obj, []


def stage_length(instances_path: Path, out_dir: Path, *, min_user_chars: int, progress_every: int) -> dict[str, Any]:
    stage_dir = out_dir / "01_length"
    passed_path = stage_dir / "length_passed.jsonl"
    rejected_path = stage_dir / "length_rejected.jsonl"
    summary_path = stage_dir / "summary.json"
    stage_dir.mkdir(parents=True, exist_ok=True)
    stats = Counter()
    with passed_path.open("w", encoding="utf-8") as passed_f, rejected_path.open("w", encoding="utf-8") as rejected_f:
        for row in iter_jsonl(instances_path):
            stats["input"] += 1
            chars = effective_user_chars(row)
            status = "passed" if chars >= min_user_chars else "rejected"
            out = merge_cleaning(row, "length", {"status": status, "effective_user_chars": chars, "min_user_chars": min_user_chars})
            if status == "passed":
                stats["passed"] += 1
                passed_f.write(json.dumps(out, ensure_ascii=False) + "\n")
            else:
                stats["rejected"] += 1
                rejected_f.write(json.dumps(out, ensure_ascii=False) + "\n")
            if progress_every and stats["input"] % progress_every == 0:
                print(f"[length] processed={stats['input']} passed={stats['passed']} rejected={stats['rejected']}", flush=True)
    summary = {**stats, "min_user_chars": min_user_chars, "created_at": now_iso()}
    write_json(summary_path, summary)
    return summary


def fixture_declared(instance: dict[str, Any]) -> bool:
    return bool(instance.get("fixtures") or [])


def fixture_resolution_status(instance: dict[str, Any], raw_root: Path) -> tuple[str, dict[str, Any]]:
    fixtures = instance.get("fixtures") or []
    if not fixtures:
        return "no_fixture_declared", {"declared": 0, "resolved": 0, "total_bytes": 0, "resolved_files": []}
    try:
        info = resolve_instance_fixtures(instance, raw_root)
    except Exception as exc:
        return "rejected", {"declared": len(fixtures), "error": f"{type(exc).__name__}: {exc}"}
    missing = info.get("missing") or []
    external = info.get("external") or []
    resolved = info.get("fixtures") or []
    status = "passed" if not missing and not external and len(resolved) == len(fixtures) else "rejected"
    resolved_files = []
    for item in resolved:
        resolved_files.append(
            {
                "declared_path": item.get("target_path") or item.get("source_path"),
                "raw_source_path": item.get("raw_source_path") or item.get("source_path"),
                "bytes": item.get("bytes"),
            }
        )
    detail = {
        "declared": len(fixtures),
        "resolved": len(resolved),
        "missing": missing,
        "external": external,
        "total_bytes": int(info.get("total_bytes") or 0),
        "resolved_files": resolved_files,
    }
    return status, detail


def stage_fixture(instances_path: Path, out_dir: Path, raw_root: Path, *, progress_every: int) -> dict[str, Any]:
    stage_dir = out_dir / "02_fixture"
    passed_path = stage_dir / "fixture_passed.jsonl"
    rejected_path = stage_dir / "fixture_rejected.jsonl"
    summary_path = stage_dir / "summary.json"
    stage_dir.mkdir(parents=True, exist_ok=True)
    stats = Counter()
    with passed_path.open("w", encoding="utf-8") as passed_f, rejected_path.open("w", encoding="utf-8") as rejected_f:
        for row in iter_jsonl(instances_path):
            stats["input"] += 1
            if fixture_declared(row):
                stats["declared"] += 1
            status, detail = fixture_resolution_status(row, raw_root)
            out = merge_cleaning(row, "fixture", {"status": status, **detail})
            if status in {"passed", "no_fixture_declared"}:
                stats["passed"] += 1
                stats[f"fixture_{status}"] += 1
                passed_f.write(json.dumps(out, ensure_ascii=False) + "\n")
            else:
                stats["rejected"] += 1
                rejected_f.write(json.dumps(out, ensure_ascii=False) + "\n")
            if progress_every and stats["input"] % progress_every == 0:
                print(f"[fixture] processed={stats['input']} passed={stats['passed']} rejected={stats['rejected']}", flush=True)
    summary = {**stats, "created_at": now_iso()}
    write_json(summary_path, summary)
    return summary


def redaction_record_status(restored: dict[str, Any], replacements: list[dict[str, Any]]) -> str:
    if has_redaction_marker(restored):
        return "remaining_redaction"
    if any(rep.get("ambiguous") for rep in replacements):
        return "ambiguous_restored"
    if replacements:
        return "restored"
    return "clean"


def is_task_source_redaction(field_path: str) -> bool:
    return str(field_path or "").startswith(TASK_SOURCE_REDACTION_PREFIXES)


def build_high_confidence_redaction_record(row: dict[str, Any], replacements: list[dict[str, Any]]) -> dict[str, Any]:
    task_source_replacements = [rep for rep in replacements if is_task_source_redaction(str(rep.get("field_path") or ""))]
    low_confidence = [
        rep
        for rep in task_source_replacements
        if rep.get("status") not in HIGH_CONFIDENCE_REDACTION_STATUSES
    ]
    reasons = []
    if low_confidence:
        reasons.append("low_confidence_task_source_restore")
    if has_redaction_marker({"user_messages": row.get("user_messages"), "fixtures": row.get("fixtures")}):
        reasons.append("remaining_task_source_redaction")
    status = "rejected" if reasons else "passed"
    reference_output_replacements = [rep for rep in replacements if str(rep.get("field_path") or "").startswith("reference_output")]
    return merge_cleaning(
        row,
        "redaction_high_confidence",
        {
            "status": status,
            "reject_reasons": reasons,
            "accepted_statuses": sorted(HIGH_CONFIDENCE_REDACTION_STATUSES),
            "task_source_replacement_count": len(task_source_replacements),
            "low_confidence_task_source_replacement_count": len(low_confidence),
            "ignored_reference_output_replacement_count": len(reference_output_replacements),
        },
    )


def high_confidence_redaction_path(out_dir: Path) -> Path:
    return out_dir / "03_redaction" / "redacted_restored_high_confidence.jsonl"


def stage_redaction(instances_path: Path, out_dir: Path, raw_root: Path, *, progress_every: int) -> dict[str, Any]:
    stage_dir = out_dir / "03_redaction"
    out_path = stage_dir / "redacted_restored.jsonl"
    high_conf_path = high_confidence_redaction_path(out_dir)
    high_conf_rejected_path = stage_dir / "redacted_restored_high_confidence_rejected.jsonl"
    manifest_path = stage_dir / "redacted_restore_manifest.jsonl"
    summary_path = stage_dir / "summary.json"
    stage_dir.mkdir(parents=True, exist_ok=True)
    stats = Counter()
    status_counter = Counter()
    high_conf_counter = Counter()
    candidate_cache: dict[str, list[RedactionCandidate]] = {}
    with (
        out_path.open("w", encoding="utf-8") as out_f,
        high_conf_path.open("w", encoding="utf-8") as high_conf_f,
        high_conf_rejected_path.open("w", encoding="utf-8") as high_conf_rejected_f,
        manifest_path.open("w", encoding="utf-8") as manifest_f,
    ):
        for row in iter_jsonl(instances_path):
            stats["input"] += 1
            sid = source_session_id(row)
            if sid not in candidate_cache:
                candidate_cache[sid] = load_redaction_candidates(raw_root / sid)
            candidates = candidate_cache[sid]
            restored, replacements = restore_object(deepcopy(row), candidates, source_target_ts(row))
            status = redaction_record_status(restored, replacements)
            status_counter[status] += 1
            if replacements:
                stats["with_replacements"] += 1
                for rep in replacements:
                    status_counter[str(rep.get("status"))] += 1
                manifest_f.write(
                    json.dumps(
                        {
                            "instance_id": row.get("instance_id"),
                            "session_id": sid,
                            "raw_session_dir": str(raw_root / sid),
                            "replacements": replacements,
                        },
                        ensure_ascii=False,
                    )
                    + "\n"
                )
            out = merge_cleaning(
                restored,
                "redaction",
                {
                    "status": status,
                    "replacement_count": len(replacements),
                    "ambiguous_count": sum(1 for rep in replacements if rep.get("ambiguous")),
                },
            )
            out = build_high_confidence_redaction_record(out, replacements)
            high_conf = ((out.get("cleaning") or {}).get("redaction_high_confidence") or {})
            high_conf_counter[str(high_conf.get("status"))] += 1
            if high_conf.get("status") == "passed":
                high_conf_f.write(json.dumps(out, ensure_ascii=False) + "\n")
            else:
                high_conf_rejected_f.write(json.dumps(out, ensure_ascii=False) + "\n")
            out_f.write(json.dumps(out, ensure_ascii=False) + "\n")
            if progress_every and stats["input"] % progress_every == 0:
                print(f"[redaction] processed={stats['input']} status={dict(status_counter)}", flush=True)
    summary = {
        **stats,
        "statuses": dict(status_counter),
        "high_confidence": dict(high_conf_counter),
        "created_at": now_iso(),
    }
    write_json(summary_path, summary)
    return summary


def check_url_once(url: str, timeout: float) -> dict[str, Any]:
    started = time.time()
    detail: dict[str, Any] = {"url": url, "reachable": False, "status_code": None, "error": None, "elapsed_ms": None}
    try:
        with httpx.Client(timeout=timeout, follow_redirects=True, trust_env=True, headers={"User-Agent": "enterprise-clawbench-construction/1.0"}) as client:
            resp = client.head(url)
            if resp.status_code in {405, 403, 404} or resp.status_code >= 500:
                resp = client.get(url, headers={"Range": "bytes=0-2048"})
            detail["status_code"] = resp.status_code
            detail["final_url"] = str(resp.url)
            detail["reachable"] = 200 <= resp.status_code < 400
            if resp.status_code in {401, 403}:
                detail["blocked_or_login_required"] = True
    except Exception as exc:
        detail["error"] = f"{type(exc).__name__}: {exc}"
    detail["elapsed_ms"] = int((time.time() - started) * 1000)
    return detail


def check_url(url: str, *, attempts: int, timeout: float) -> dict[str, Any]:
    tries = []
    for attempt in range(1, attempts + 1):
        result = check_url_once(url, timeout)
        result["attempt"] = attempt
        tries.append(result)
        if result.get("reachable"):
            break
        if attempt < attempts:
            time.sleep(min(2.0, 0.25 * attempt))
    best = next((item for item in tries if item.get("reachable")), tries[-1])
    return {"url": url, "attempts": len(tries), "reachable": bool(best.get("reachable")), "best": best, "tries": tries}


def stage_network(
    redacted_path: Path,
    out_dir: Path,
    *,
    workers: int,
    attempts: int,
    timeout: float,
    progress_every: int,
) -> dict[str, Any]:
    stage_dir = out_dir / "03b_network"
    pass_path = stage_dir / "redacted_restored.networkpass.jsonl"
    reject_path = stage_dir / "redacted_restored.networkreject.jsonl"
    audit_path = stage_dir / "network_audit.jsonl"
    summary_path = stage_dir / "summary.json"
    stage_dir.mkdir(parents=True, exist_ok=True)
    rows = read_jsonl(redacted_path)
    urls_by_id = {str(row.get("instance_id")): extract_instance_urls(row) for row in rows}
    unique_urls = sorted({url for urls in urls_by_id.values() for url in urls if is_public_url_candidate(url)})
    print(f"[network] unique_urls={len(unique_urls)} workers={workers} attempts={attempts} timeout={timeout}", flush=True)
    url_results: dict[str, dict[str, Any]] = {}
    if unique_urls:
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
            future_to_url = {executor.submit(check_url, url, attempts=attempts, timeout=timeout): url for url in unique_urls}
            done = 0
            for future in concurrent.futures.as_completed(future_to_url):
                url = future_to_url[future]
                try:
                    url_results[url] = future.result()
                except Exception as exc:
                    url_results[url] = {"url": url, "attempts": 0, "reachable": False, "best": {"error": f"{type(exc).__name__}: {exc}"}}
                done += 1
                if progress_every and (done == 1 or done % progress_every == 0 or done == len(unique_urls)):
                    reachable = sum(1 for item in url_results.values() if item.get("reachable"))
                    print(f"[network] checked_urls={done}/{len(unique_urls)} reachable={reachable}", flush=True)
    stats = Counter()
    with pass_path.open("w", encoding="utf-8") as pass_f, reject_path.open("w", encoding="utf-8") as reject_f, audit_path.open("w", encoding="utf-8") as audit_f:
        for row in rows:
            stats["input"] += 1
            iid = str(row.get("instance_id"))
            urls = [url for url in urls_by_id.get(iid, []) if is_public_url_candidate(url)]
            details = [url_results[url] for url in urls if url in url_results]
            reachable = [item for item in details if item.get("reachable")]
            if not urls:
                status = "no_external_url"
            elif reachable:
                status = "pass"
            else:
                status = "rejected"
            audit = {
                "instance_id": iid,
                "url_count": len(urls),
                "reachable_count": len(reachable),
                "unreachable_count": len(urls) - len(reachable),
                "sample_network_pass": status in {"pass", "no_external_url"},
                "urls": details,
            }
            audit_f.write(json.dumps(audit, ensure_ascii=False) + "\n")
            out = merge_cleaning(row, "network", {"status": status, **{k: audit[k] for k in ("url_count", "reachable_count", "unreachable_count")}})
            if status in {"pass", "no_external_url"}:
                stats["passed"] += 1
                stats[status] += 1
                pass_f.write(json.dumps(out, ensure_ascii=False) + "\n")
            else:
                stats["rejected"] += 1
                reject_f.write(json.dumps(out, ensure_ascii=False) + "\n")
    summary = {**stats, "unique_urls": len(unique_urls), "created_at": now_iso()}
    write_json(summary_path, summary)
    return summary


def has_usable_fixture(row: dict[str, Any]) -> bool:
    fixture = (row.get("cleaning") or {}).get("fixture") or {}
    return fixture.get("status") in {"passed", "rescued"} and int(fixture.get("resolved") or 0) > 0


def stage_length_rescue(out_dir: Path) -> dict[str, Any]:
    length_dir = out_dir / "01_length"
    fixture_passed = load_by_id(out_dir / "02_fixture" / "fixture_passed.jsonl")
    redacted = load_by_id(high_confidence_redaction_path(out_dir))
    network_pass = load_by_id(out_dir / "03b_network" / "redacted_restored.networkpass.jsonl")
    stage_dir = out_dir / "05_length_rescue"
    rescued_path = stage_dir / "length_rejected.rescued.jsonl"
    final_path = stage_dir / "length_passed_final.jsonl"
    summary_path = stage_dir / "summary.json"
    stage_dir.mkdir(parents=True, exist_ok=True)
    stats = Counter()
    rescued_rows = []
    final_rows = []
    for row in iter_jsonl(length_dir / "length_passed.jsonl"):
        stats["initial_passed"] += 1
        iid = str(row.get("instance_id"))
        final_rows.append(merge_cleaning(redacted.get(iid, row), "length", {"status": "passed", "effective_user_chars": effective_user_chars(row)}))
    for row in iter_jsonl(length_dir / "length_rejected.jsonl"):
        stats["initial_rejected"] += 1
        iid = str(row.get("instance_id"))
        restored = redacted.get(iid, row)
        urls = extract_instance_urls(restored)
        network = (network_pass.get(iid, {}).get("cleaning") or {}).get("network") or {}
        fixture = fixture_passed.get(iid)
        reason = None
        if urls and network.get("status") == "pass":
            reason = "has_reachable_url"
        elif fixture and has_usable_fixture(fixture):
            reason = "has_resolved_fixture"
        if reason:
            stats["rescued"] += 1
            rescued = merge_cleaning(
                restored,
                "length",
                {
                    "status": "rescued",
                    "rescue_reason": reason,
                    "effective_user_chars": effective_user_chars(restored),
                    "reachable_url_count": int(network.get("reachable_count") or 0),
                    "resolved_fixture_count": int(((fixture.get("cleaning") or {}).get("fixture") or {}).get("resolved") or 0) if fixture else 0,
                },
            )
            rescued_rows.append(rescued)
            final_rows.append(rescued)
        else:
            stats["still_rejected"] += 1
    write_jsonl(rescued_path, rescued_rows)
    write_jsonl(final_path, final_rows)
    summary = {**stats, "final_passed": len(final_rows), "created_at": now_iso()}
    write_json(summary_path, summary)
    return summary


def stage_fixture_rescue(out_dir: Path, raw_root: Path) -> dict[str, Any]:
    stage_dir = out_dir / "06_fixture_rescue"
    rescued_path = stage_dir / "fixture_rejected.rescued.jsonl"
    final_path = stage_dir / "fixture_passed_final.jsonl"
    summary_path = stage_dir / "summary.json"
    stage_dir.mkdir(parents=True, exist_ok=True)
    redacted = load_by_id(high_confidence_redaction_path(out_dir))
    final_rows = list(iter_jsonl(out_dir / "02_fixture" / "fixture_passed.jsonl"))
    rescued_rows = []
    stats = Counter({"initial_passed": len(final_rows)})
    for row in iter_jsonl(out_dir / "02_fixture" / "fixture_rejected.jsonl"):
        stats["initial_rejected"] += 1
        iid = str(row.get("instance_id"))
        restored = redacted.get(iid, row)
        status, detail = fixture_resolution_status(restored, raw_root)
        if status == "passed":
            stats["rescued"] += 1
            rescued = merge_cleaning(restored, "fixture", {"status": "rescued", "rescue_reason": "redacted_fixture_path_restored", **detail})
            rescued_rows.append(rescued)
            final_rows.append(rescued)
        else:
            stats["still_rejected"] += 1
    write_jsonl(rescued_path, rescued_rows)
    write_jsonl(final_path, final_rows)
    summary = {**stats, "final_passed": len(final_rows), "created_at": now_iso()}
    write_json(summary_path, summary)
    return summary


def build_mechanical_record(
    instance: dict[str, Any],
    length_row: dict[str, Any] | None,
    fixture_row: dict[str, Any] | None,
    redaction_row: dict[str, Any] | None,
    network_row: dict[str, Any] | None,
) -> dict[str, Any]:
    base = deepcopy(redaction_row or instance)
    length = ((length_row or {}).get("cleaning") or {}).get("length") or {}
    fixture = ((fixture_row or {}).get("cleaning") or {}).get("fixture") or {}
    redaction = ((redaction_row or {}).get("cleaning") or {}).get("redaction") or {}
    redaction_high_confidence = ((redaction_row or {}).get("cleaning") or {}).get("redaction_high_confidence") or {}
    network = ((network_row or {}).get("cleaning") or {}).get("network") or {}
    reasons = []
    if length.get("status") not in {"passed", "rescued"}:
        reasons.append("length_not_passed")
    if fixture.get("status") not in {"passed", "rescued", "no_fixture_declared"}:
        reasons.append("fixture_not_passed")
    if redaction_high_confidence.get("status") != "passed" or has_redaction_marker({"user_messages": base.get("user_messages"), "fixtures": base.get("fixtures")}):
        reasons.append("remaining_redaction")
    if network.get("status") not in {"pass", "no_external_url"}:
        reasons.append("network_not_passed")
    status = "passed" if not reasons else "rejected"
    return merge_cleaning(
        base,
        "mechanical",
        {
            "status": status,
            "reject_reasons": reasons,
            "length_status": length.get("status"),
            "fixture_status": fixture.get("status"),
            "redaction_status": redaction.get("status"),
            "redaction_high_confidence_status": redaction_high_confidence.get("status"),
            "network_status": network.get("status"),
            "reachable_url_count": int(network.get("reachable_count") or 0),
            "resolved_fixture_count": int(fixture.get("resolved") or 0),
        },
    )


def stage_mechanical_join(out_dir: Path) -> dict[str, Any]:
    stage_dir = out_dir / "07_mechanical_join"
    usable_path = stage_dir / "mechanical_usable.jsonl"
    rejected_path = stage_dir / "mechanical_rejected.jsonl"
    summary_path = stage_dir / "summary.json"
    stage_dir.mkdir(parents=True, exist_ok=True)
    length = load_by_id(out_dir / "05_length_rescue" / "length_passed_final.jsonl")
    fixture = load_by_id(out_dir / "06_fixture_rescue" / "fixture_passed_final.jsonl")
    redaction = load_by_id(high_confidence_redaction_path(out_dir))
    network = load_by_id(out_dir / "03b_network" / "redacted_restored.networkpass.jsonl")
    stats = Counter()
    reason_counts = Counter()
    with usable_path.open("w", encoding="utf-8") as usable_f, rejected_path.open("w", encoding="utf-8") as rejected_f:
        for iid, row in redaction.items():
            stats["input"] += 1
            record = build_mechanical_record(row, length.get(iid), fixture.get(iid), row, network.get(iid))
            mech = (record.get("cleaning") or {}).get("mechanical") or {}
            if mech.get("status") == "passed":
                stats["passed"] += 1
                usable_f.write(json.dumps(record, ensure_ascii=False) + "\n")
            else:
                stats["rejected"] += 1
                for reason in mech.get("reject_reasons") or []:
                    reason_counts[reason] += 1
                rejected_f.write(json.dumps(record, ensure_ascii=False) + "\n")
    summary = {**stats, "reject_reasons": dict(reason_counts.most_common()), "created_at": now_iso()}
    write_json(summary_path, summary)
    return summary


def short_text(value: Any, limit: int) -> str:
    text = " ".join(str(value or "").split())
    return text if len(text) <= limit else text[:limit]


def fixture_paths_for_prompt(row: dict[str, Any]) -> list[str]:
    paths = []
    for fx in row.get("fixtures") or []:
        for key in ("target_path", "source_path"):
            value = str(fx.get(key) or "").strip()
            if value and value not in paths:
                paths.append(value)
    fixture = ((row.get("cleaning") or {}).get("fixture") or {})
    for item in fixture.get("resolved_files") or []:
        value = str(item.get("declared_path") or item.get("raw_source_path") or "").strip()
        if value and value not in paths:
            paths.append(value)
    return paths[:40]


def budget_user_messages(messages: list[Any], char_budget: int = SELF_CONTAIN_USER_MESSAGES_CHAR_BUDGET) -> tuple[list[str], int, int, bool]:
    normalized = [str(message or "") for message in messages]
    total_chars = sum(len(message) for message in normalized)
    if char_budget <= 0:
        return [], total_chars, 0, bool(total_chars)
    kept: list[str] = []
    remaining = char_budget
    for message in normalized:
        if remaining <= 0:
            break
        if len(message) <= remaining:
            kept.append(message)
            remaining -= len(message)
        else:
            kept.append(message[:remaining])
            remaining = 0
            break
    payload_chars = sum(len(message) for message in kept)
    return kept, total_chars, payload_chars, payload_chars < total_chars


def self_contain_payload(row: dict[str, Any]) -> dict[str, Any]:
    messages = row.get("user_messages") or []
    if not isinstance(messages, list):
        messages = [str(messages)]
    kept_messages, total_chars, payload_chars, truncated = budget_user_messages(messages)
    cleaning = row.get("cleaning") or {}
    network = cleaning.get("network") or {}
    mechanical = cleaning.get("mechanical") or {}
    network_status = network.get("status") or mechanical.get("network_status")
    reachable_url_count = int(network.get("reachable_count") or mechanical.get("reachable_url_count") or 0)
    return {
        "instance_id": row.get("instance_id"),
        "user_messages": kept_messages,
        "user_messages_total_chars": total_chars,
        "user_messages_payload_chars": payload_chars,
        "user_messages_truncated": truncated,
        "input_fixture_paths": fixture_paths_for_prompt(row),
        "network_status": network_status,
        "reachable_url_count": reachable_url_count,
        "urls": extract_instance_urls(row)[:20],
        "reference_output": short_text(row.get("reference_output"), 1200),
    }


def build_self_contain_prompt(payload: dict[str, Any]) -> str:
    return f"""你要判断一个企业 Agent 真实任务实例是否适合改写成 self-contained benchmark 题目。

你可以使用 user_messages、input_fixture_paths、urls 和 reference_output 来推断任务。
reference_output 是当时 agent 的回答，只能帮助理解反推用户原意，不能作为标准答案。
URL 可达性已经由程序检查并写入 network_status / reachable_url_count。若 network_status="pass" 或 reachable_url_count>0，不得以 URL 不可达作为拒绝理由。

判为 true 必须同时满足：
1. 能从 user_messages 和 reference_output 推断出用户实际要完成什么任务。
2. user_messages、fixture path、urls 这些已提供信息足以支持完成该任务。

这里只做可用性判定，不要改写题面。

任务实例：
{json.dumps(payload, ensure_ascii=False, indent=2)}

只返回一个短 JSON object，不要 markdown，不要额外解释。格式：
{{
  "instance_id": "{payload.get("instance_id")}",
  "self_contained": true,
  "reason_code": "enough_prompt_and_fixture",
  "brief_reason": "任务目标和输入材料都清楚。"
}}
"""


def build_prompt_rewrite_prompt(payload: dict[str, Any], decision: dict[str, Any]) -> str:
    return f"""你要把一个已经判定为可做的企业 Agent 真实任务实例改写成 benchmark 题面。

要求：
1. 输出必须是可直接发给 agent 的单轮用户题面。
2. 保留真实业务场景、人物/员工编号、链接、附件提法、语气风格和口语化色彩。
3. 可以整理无意义换行和格式符，让题面更工整。最终返回的应该是方便阅读、格式规整的benchmark题目
4. 不要泄漏评分规则、rubric、reference_output 或“benchmark”字样。
5. 不要编造用户没有要求的新任务；如果原始附件说明比较模糊，也保留这种风格。

任务实例：
{json.dumps(payload, ensure_ascii=False, indent=2)}

可用性判定：
{json.dumps(decision, ensure_ascii=False, indent=2)}

只输出题面正文，不要 JSON，不要 markdown 代码块，不要解释。"""


def call_openai_chat(
    api_key: str,
    base_url: str,
    model: str,
    prompt: str,
    *,
    timeout: float,
    max_tokens: int = 1024,
    system_message: str = "你是严格的数据清洗审查员。必须只返回合法 JSON。",
) -> str:
    url = base_url.rstrip("/")
    if not url.endswith("/chat/completions"):
        url = url + "/chat/completions"
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_message},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0,
        "max_tokens": max_tokens,
    }
    request = urllib.request.Request(
        url,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code}: {body[:500]}") from exc
    choices = data.get("choices") or []
    if not choices:
        raise RuntimeError(f"no choices: {str(data)[:500]}")
    return str((choices[0].get("message") or {}).get("content") or "")


def parse_llm_json(text: str) -> dict[str, Any]:
    try:
        return extract_json(text)
    except Exception:
        match = re.search(r"\{.*\}", text, flags=re.S)
        if not match:
            raise
        return json.loads(match.group(0))


def bool_from_llm(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return value.strip().lower() in {"true", "yes", "y", "1", "是", "合格", "通过", "pass", "accepted"}
    return bool(value)


def normalize_self_contain(obj: dict[str, Any], instance_id: str) -> dict[str, Any]:
    self_contained = bool_from_llm(obj.get("self_contained"))
    return {
        "instance_id": instance_id,
        "self_contained": self_contained,
        "reason_code": short_text(obj.get("reason_code") or ("accepted" if self_contained else "rejected"), 80),
        "brief_reason": short_text(obj.get("brief_reason"), 180),
        "rewritten_prompt": "",
    }


def clean_rewritten_prompt(text: str) -> str:
    cleaned = str(text or "").strip()
    cleaned = re.sub(r"^```(?:\w+)?\s*", "", cleaned)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    return cleaned.strip()


def decide_self_contain_one(
    payload: dict[str, Any],
    *,
    api_key: str,
    base_url: str,
    model: str,
    max_attempts: int,
    timeout: float,
) -> dict[str, Any]:
    prompt = build_self_contain_prompt(payload)
    last_error: Exception | None = None
    for attempt in range(1, max_attempts + 1):
        try:
            text = call_openai_chat(api_key, base_url, model, prompt, timeout=timeout, max_tokens=700)
            parsed = parse_llm_json(text)
            decision = normalize_self_contain(parsed, str(payload.get("instance_id") or ""))
            return {"decision": decision, "raw_text": text, "attempts": attempt}
        except Exception as exc:
            last_error = exc
            if attempt < max_attempts:
                time.sleep(min(30.0, 1.5 * attempt + 2 ** (attempt - 1)))
    raise RuntimeError(f"{type(last_error).__name__}: {last_error}")


def rewrite_self_contain_prompt_one(
    payload: dict[str, Any],
    decision: dict[str, Any],
    *,
    api_key: str,
    base_url: str,
    model: str,
    max_attempts: int,
    timeout: float,
) -> dict[str, Any]:
    prompt = build_prompt_rewrite_prompt(payload, decision)
    last_error: Exception | None = None
    for attempt in range(1, max_attempts + 1):
        try:
            text = call_openai_chat(
                api_key,
                base_url,
                model,
                prompt,
                timeout=timeout,
                max_tokens=1200,
                system_message="你是企业任务题面改写员。只输出最终用户题面正文。",
            )
            rewritten = clean_rewritten_prompt(text)
            if len(rewritten) < 8:
                raise ValueError("rewritten prompt too short")
            return {"rewritten_prompt": rewritten, "raw_text": text, "attempts": attempt}
        except Exception as exc:
            last_error = exc
            if attempt < max_attempts:
                time.sleep(min(30.0, 1.5 * attempt + 2 ** (attempt - 1)))
    raise RuntimeError(f"{type(last_error).__name__}: {last_error}")


def judge_self_contain_one(
    row: dict[str, Any],
    *,
    api_key: str,
    base_url: str,
    model: str,
    max_attempts: int,
    timeout: float,
    rewrite_prompt: bool = False,
) -> dict[str, Any]:
    payload = self_contain_payload(row)
    decision_result = decide_self_contain_one(
        payload,
        api_key=api_key,
        base_url=base_url,
        model=model,
        max_attempts=max_attempts,
        timeout=timeout,
    )
    decision = decision_result["decision"]
    attempts = int(decision_result["attempts"])
    if rewrite_prompt and decision.get("self_contained"):
        rewrite_result = rewrite_self_contain_prompt_one(
            payload,
            decision,
            api_key=api_key,
            base_url=base_url,
            model=model,
            max_attempts=max_attempts,
            timeout=timeout,
        )
        decision["rewritten_prompt"] = rewrite_result["rewritten_prompt"]
        attempts += int(rewrite_result["attempts"])
    return {"decision": decision, "attempts": attempts}


def stage_self_contain(
    out_dir: Path,
    *,
    api_key: str,
    base_url: str,
    model: str,
    workers: int,
    max_attempts: int,
    timeout: float,
    limit: int | None,
    resume: bool,
    progress_every: int,
    rewrite_prompt: bool = False,
) -> dict[str, Any]:
    stage_dir = out_dir / "08_self_contain"
    decisions_path = stage_dir / "self_contain_decisions.jsonl"
    kept_path = stage_dir / "self_contain.jsonl"
    rejected_path = stage_dir / "self_contain_rejected.jsonl"
    failed_path = stage_dir / "self_contain_failed.jsonl"
    summary_path = stage_dir / "summary.json"
    stage_dir.mkdir(parents=True, exist_ok=True)
    if not resume:
        for path in (decisions_path, kept_path, rejected_path, failed_path, summary_path):
            if path.exists():
                path.unlink()
    done_ids = set()
    for path in (decisions_path,):
        if path.exists():
            done_ids.update(str(row.get("instance_id")) for row in iter_jsonl(path))
    rows = [row for row in iter_jsonl(out_dir / "07_mechanical_join" / "mechanical_usable.jsonl") if str(row.get("instance_id")) not in done_ids]
    if limit is not None:
        rows = rows[:limit]
    lock = threading.Lock()
    stats = Counter()
    start = time.time()
    print(f"[self_contain] selected={len(rows)} resume={resume} workers={workers} model={model}", flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
        future_to_row = {
            executor.submit(
                judge_self_contain_one,
                row,
                api_key=api_key,
                base_url=base_url,
                model=model,
                max_attempts=max_attempts,
                timeout=timeout,
                rewrite_prompt=rewrite_prompt,
            ): row
            for row in rows
        }
        for future in concurrent.futures.as_completed(future_to_row):
            row = future_to_row[future]
            iid = str(row.get("instance_id"))
            try:
                result = future.result()
                decision = result["decision"]
                decision_row = {**decision, "attempts": result["attempts"], "judged_at": now_iso()}
                append_jsonl(decisions_path, decision_row, lock)
                out = merge_cleaning(row, "self_contain", decision)
                if decision.get("self_contained"):
                    stats["kept"] += 1
                    append_jsonl(kept_path, out, lock)
                else:
                    stats["rejected"] += 1
                    append_jsonl(rejected_path, out, lock)
            except Exception as exc:
                stats["failed"] += 1
                append_jsonl(failed_path, {"instance_id": iid, "error": f"{type(exc).__name__}: {exc}", "failed_at": now_iso(), "payload": self_contain_payload(row)}, lock)
            stats["processed"] += 1
            if progress_every and (stats["processed"] == 1 or stats["processed"] % progress_every == 0 or stats["processed"] == len(rows)):
                elapsed = time.time() - start
                rate = stats["processed"] / elapsed * 60 if elapsed else 0.0
                print(f"[self_contain] processed={stats['processed']}/{len(rows)} kept={stats['kept']} rejected={stats['rejected']} failed={stats['failed']} rate_per_min={rate:.2f}", flush=True)
    total_decisions = sum(1 for _ in iter_jsonl(decisions_path)) if decisions_path.exists() else 0
    total_kept = sum(1 for _ in iter_jsonl(kept_path)) if kept_path.exists() else 0
    total_rejected = sum(1 for _ in iter_jsonl(rejected_path)) if rejected_path.exists() else 0
    total_failed = sum(1 for _ in iter_jsonl(failed_path)) if failed_path.exists() else 0
    summary = {
        "input_this_run": len(rows),
        "decisions": total_decisions,
        "kept": total_kept,
        "rejected": total_rejected,
        "failed": total_failed,
        "model": model,
        "created_at": now_iso(),
    }
    write_json(summary_path, summary)
    return summary


def build_big_class_prompt(row: dict[str, Any]) -> str:
    classes = "\n".join(f"- {key}: {desc}" for key, desc in BIG_CLASS_DEFINITIONS.items())
    rewritten_prompt = (
        ((row.get("cleaning") or {}).get("self_contain") or {}).get("rewritten_prompt")
        or row.get("benchmark_prompt")
        or row.get("agent_prompt")
    )
    payload = {
        "instance_id": row.get("instance_id"),
        "rewritten_prompt": short_text(rewritten_prompt, 1200),
        "business_task": short_text(row.get("business_task"), 160),
        "intent_zh": short_text(row.get("intent_zh"), 360),
    }
    return f"""你要把 self-contained 企业 Agent benchmark 题目归入一个主大类。

分类原则：
1. 大类表示真实公司中最自然负责该任务的岗位/职能，不是任务表面形态。
2. 不要根据输出文件格式分类。例如 HTML/PPT 可能是产品交付、市场传播、销售赋能或前端工程，必须看业务目标。
3. 不要根据输入文件格式分类。例如 Excel 可能是财务、HR、销售或产品项目任务。
4. 若任务是个人娱乐、闲聊、不可复现、明显非企业工作，选择 out_of_scope_non_enterprise。
5. 若多个岗位都合理，选最主要责任岗位，并在 secondary_classes 中列出次要岗位。

可选大类：
{classes}

任务 JSON：
{json.dumps(payload, ensure_ascii=False, indent=2)}

只返回 JSON object：
{{
  "big_class": "engineering_it_systems",
  "confidence": 0.82,
  "reason": "用户主要要求分析技术资料或完成系统工具相关任务。",
  "secondary_classes": [],
  "is_ambiguous": false,
  "evidence_used": ["rewritten_prompt", "business_task"]
}}
"""


def classify_big_class_one(row: dict[str, Any], *, api_key: str, base_url: str, model: str, max_attempts: int, timeout: float) -> dict[str, Any]:
    prompt = build_big_class_prompt(row)
    last_error: Exception | None = None
    for attempt in range(1, max_attempts + 1):
        try:
            text = call_openai_chat(api_key, base_url, model, prompt, timeout=timeout, max_tokens=800)
            parsed = parse_llm_json(text)
            normalized = normalize_llm_result(parsed)
            return {"instance_id": row.get("instance_id"), **normalized, "model": model, "classified_at": now_iso(), "attempts": attempt}
        except Exception as exc:
            last_error = exc
            if attempt < max_attempts:
                time.sleep(min(30.0, 1.5 * attempt + 2 ** (attempt - 1)))
    raise RuntimeError(f"{type(last_error).__name__}: {last_error}")


def stage_big_class(
    out_dir: Path,
    *,
    api_key: str,
    base_url: str,
    model: str,
    workers: int,
    max_attempts: int,
    timeout: float,
    limit: int | None,
    resume: bool,
    progress_every: int,
) -> dict[str, Any]:
    stage_dir = out_dir / "09_big_class"
    out_path = stage_dir / "self_contain.big_class.jsonl"
    failed_path = stage_dir / "self_contain.big_class_failed.jsonl"
    summary_path = stage_dir / "summary.json"
    stage_dir.mkdir(parents=True, exist_ok=True)
    if not resume:
        for path in (out_path, failed_path, summary_path):
            if path.exists():
                path.unlink()
    done_ids = set()
    for path in (out_path,):
        if path.exists():
            done_ids.update(str(row.get("instance_id")) for row in iter_jsonl(path))
    rows = [row for row in iter_jsonl(out_dir / "08_self_contain" / "self_contain.jsonl") if str(row.get("instance_id")) not in done_ids]
    if limit is not None:
        rows = rows[:limit]
    lock = threading.Lock()
    stats = Counter()
    print(f"[big_class] selected={len(rows)} resume={resume} workers={workers} model={model}", flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
        future_to_row = {
            executor.submit(classify_big_class_one, row, api_key=api_key, base_url=base_url, model=model, max_attempts=max_attempts, timeout=timeout): row
            for row in rows
        }
        for future in concurrent.futures.as_completed(future_to_row):
            row = future_to_row[future]
            try:
                result = future.result()
                append_jsonl(out_path, result, lock)
                stats["completed"] += 1
            except Exception as exc:
                stats["failed"] += 1
                append_jsonl(failed_path, {"instance_id": row.get("instance_id"), "error": f"{type(exc).__name__}: {exc}", "failed_at": now_iso()}, lock)
            if progress_every and (stats["completed"] + stats["failed"]) % progress_every == 0:
                print(f"[big_class] processed={stats['completed'] + stats['failed']}/{len(rows)} failed={stats['failed']}", flush=True)
    all_rows = read_jsonl(out_path) if out_path.exists() else []
    summary = {
        "input_this_run": len(rows),
        "completed": len(all_rows),
        "failed": sum(1 for _ in iter_jsonl(failed_path)) if failed_path.exists() else 0,
        "big_class_dist": dict(Counter(str(row.get("big_class")) for row in all_rows).most_common()),
        "model": model,
        "created_at": now_iso(),
    }
    write_json(summary_path, summary)
    return summary


def run_mechanical(args: argparse.Namespace) -> dict[str, Any]:
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    summaries = {}
    instances = Path(args.instances)
    raw_root = Path(args.raw_root)
    summaries["length"] = stage_length(instances, out_dir, min_user_chars=args.min_user_chars, progress_every=args.progress_every)
    summaries["fixture"] = stage_fixture(instances, out_dir, raw_root, progress_every=args.progress_every)
    summaries["redaction"] = stage_redaction(instances, out_dir, raw_root, progress_every=args.progress_every)
    summaries["network"] = stage_network(
        high_confidence_redaction_path(out_dir),
        out_dir,
        workers=args.network_workers,
        attempts=args.network_attempts,
        timeout=args.network_timeout,
        progress_every=args.progress_every,
    )
    summaries["length_rescue"] = stage_length_rescue(out_dir)
    print(f"[length_rescue] {json.dumps(summaries['length_rescue'], ensure_ascii=False)}", flush=True)
    summaries["fixture_rescue"] = stage_fixture_rescue(out_dir, raw_root)
    print(f"[fixture_rescue] {json.dumps(summaries['fixture_rescue'], ensure_ascii=False)}", flush=True)
    summaries["mechanical_join"] = stage_mechanical_join(out_dir)
    print(f"[mechanical_join] {json.dumps(summaries['mechanical_join'], ensure_ascii=False)}", flush=True)
    write_json(out_dir / "pipeline_summary.json", {"created_at": now_iso(), "summaries": summaries})
    return summaries


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--instances", default=str(DEFAULT_INSTANCES))
    parser.add_argument("--raw-root", default=str(DEFAULT_RAW_ROOT))
    parser.add_argument("--out-dir", default=str(DEFAULT_OUT_DIR))
    parser.add_argument("--until", choices=("mechanical", "self_contain", "big_class"), default="mechanical")
    parser.add_argument("--min-user-chars", type=int, default=10)
    parser.add_argument("--progress-every", type=int, default=500)
    parser.add_argument("--network-workers", type=int, default=32)
    parser.add_argument("--network-attempts", type=int, default=3)
    parser.add_argument("--network-timeout", type=float, default=8.0)
    parser.add_argument("--api-key-env", default="DMX_API_KEY")
    parser.add_argument("--base-url", default="https://www.dmxapi.cn/v1")
    parser.add_argument("--self-contain-model", default="claude-sonnet-4-6")
    parser.add_argument("--big-class-model", default="gpt-4o-mini")
    parser.add_argument("--llm-workers", type=int, default=8)
    parser.add_argument("--llm-max-attempts", type=int, default=4)
    parser.add_argument("--llm-timeout", type=float, default=120.0)
    parser.add_argument("--llm-limit", type=int, default=None)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--skip-mechanical", action="store_true")
    parser.add_argument("--skip-self-contain", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not args.skip_mechanical:
        summaries = run_mechanical(args)
        print(json.dumps({"mechanical": summaries}, ensure_ascii=False, indent=2), flush=True)
    if args.until in {"self_contain", "big_class"} and not args.skip_self_contain:
        api_key = os.environ.get(args.api_key_env)
        if not api_key:
            raise SystemExit(f"{args.api_key_env} required for self_contain")
        summary = stage_self_contain(
            Path(args.out_dir),
            api_key=api_key,
            base_url=args.base_url,
            model=args.self_contain_model,
            workers=args.llm_workers,
            max_attempts=args.llm_max_attempts,
            timeout=args.llm_timeout,
            limit=args.llm_limit,
            resume=args.resume,
            progress_every=max(1, args.progress_every),
        )
        print(json.dumps({"self_contain": summary}, ensure_ascii=False, indent=2), flush=True)
    if args.until == "big_class":
        api_key = os.environ.get(args.api_key_env)
        if not api_key:
            raise SystemExit(f"{args.api_key_env} required for big_class")
        summary = stage_big_class(
            Path(args.out_dir),
            api_key=api_key,
            base_url=args.base_url,
            model=args.big_class_model,
            workers=args.llm_workers,
            max_attempts=args.llm_max_attempts,
            timeout=args.llm_timeout,
            limit=args.llm_limit,
            resume=args.resume,
            progress_every=max(1, args.progress_every),
        )
        print(json.dumps({"big_class": summary}, ensure_ascii=False, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
