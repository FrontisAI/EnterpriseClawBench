from __future__ import annotations

import datetime as dt
import json
import re
from pathlib import Path
from typing import Any, Iterator


INPUT_DIR_NAMES = ("inputs", "input")
OUTPUT_DIR_NAMES = ("outputs", "output")
HISTORY_FILES = ("history.jsonl", "messages.json")
IGNORED_DIR_NAMES = {
    ".cache",
    ".codex",
    ".deepagents_runtime",
    ".deepagents_state",
    ".lark-cli",
    ".local",
    ".npm",
    ".openclaw",
    ".work",
    "conversation_history",
    "memory",
    "memory_compact",
    "node_modules",
    "repos",
    "tasks",
}

SANDBOX_INPUT_PATH_RE = re.compile(r"(?:/root|/workspace)/inputs?/[^\s,，。；;：:)）\]}]+")


def iso_from_ts(value: Any) -> str | None:
    if value is None:
        return None
    try:
        ts = float(value)
    except Exception:
        return None
    return dt.datetime.fromtimestamp(ts, tz=dt.timezone.utc).astimezone().isoformat()


def session_dirs(
    raw_dir: Path,
    max_sessions: int | None = None,
    session_ids: list[str] | None = None,
) -> list[Path]:
    if not raw_dir.exists():
        return []
    dirs = [p for p in sorted(raw_dir.iterdir()) if p.is_dir()]
    if session_ids:
        wanted = {str(item) for item in session_ids}
        dirs = [p for p in dirs if p.name in wanted]
    if max_sessions is not None:
        dirs = dirs[: max(0, int(max_sessions))]
    return dirs


def iter_history_events(history_path: Path) -> Iterator[tuple[int, dict[str, Any], bool]]:
    with history_path.open(encoding="utf-8", errors="replace") as f:
        for idx, line in enumerate(f):
            if not line.strip():
                continue
            has_unicode_escape = "\\u" in line
            try:
                yield idx, json.loads(line), has_unicode_escape
            except Exception:
                continue


def history_event_to_message(obj: dict[str, Any], idx: int) -> dict[str, Any] | None:
    event_type = obj.get("type")
    ts = obj.get("ts")
    created_at = iso_from_ts(ts)
    if event_type == "message":
        role = obj.get("role")
        if role not in {"user", "assistant"}:
            return None
        content = obj.get("content")
        return {
            "role": role,
            "type": "text" if role == "assistant" else None,
            "content": content if isinstance(content, str) else "" if content is None else str(content),
            "created_at": created_at,
            "message_id": obj.get("message_id") or f"m{idx:06d}",
        }
    if event_type in {"tool_call", "tool_result"}:
        payload = obj.get("data") or obj.get("payload") or {}
        return {
            "role": "assistant",
            "type": event_type,
            "payload": payload,
            "created_at": created_at,
            "message_id": obj.get("message_id") or payload.get("tool_call_id") or f"m{idx:06d}",
            "is_error": bool(obj.get("is_error") or payload.get("status") == "error"),
        }
    return None


def messages_from_messages_json(messages_path: Path) -> list[dict[str, Any]]:
    try:
        obj = json.loads(messages_path.read_text(encoding="utf-8"))
    except Exception:
        return []
    messages: list[dict[str, Any]] = []
    for idx, msg in enumerate(obj.get("messages") or []):
        role = msg.get("role")
        if role not in {"user", "assistant"}:
            continue
        messages.append({
            "role": role,
            "type": "text" if role == "assistant" else None,
            "content": msg.get("content") or "",
            "created_at": msg.get("created_at"),
            "message_id": msg.get("message_id") or f"m{idx:06d}",
        })
    return messages


def trace_from_session_dir(session_dir: Path) -> dict[str, Any] | None:
    session_id = session_dir.name
    history_path = session_dir / "history.jsonl"
    messages: list[dict[str, Any]] = []
    if history_path.exists():
        for idx, obj, _has_unicode_escape in iter_history_events(history_path):
            msg = history_event_to_message(obj, idx)
            if msg is not None:
                messages.append(msg)
    if not messages:
        messages_path = session_dir / "messages.json"
        if messages_path.exists():
            messages = messages_from_messages_json(messages_path)
    if not messages:
        return None
    started = next((m.get("created_at") for m in messages if m.get("created_at")), None)
    return {"trace_id": session_id, "session_id": session_id, "started_at": started, "messages": messages}


def extract_sandbox_paths(text: str) -> list[str]:
    paths: list[str] = []
    for match in SANDBOX_INPUT_PATH_RE.finditer(text or ""):
        value = clean_sandbox_path(match.group(0))
        if value not in paths:
            paths.append(value)
    return paths


def clean_sandbox_path(value: str) -> str:
    cleaned = str(value or "").strip().strip("`\"'“”‘’")
    cleaned = cleaned.split("`", 1)[0].split("（", 1)[0].split("(", 1)[0]
    return cleaned.rstrip(".,，。；;:：")


def shallow_dir_stats(path: Path) -> dict[str, Any]:
    if not path.exists() or not path.is_dir():
        return {"exists": False, "file_count": 0, "bytes": 0, "examples": []}
    files = [p for p in sorted(path.iterdir()) if p.is_file()]
    total_bytes = sum(p.stat().st_size for p in files)
    return {
        "exists": True,
        "file_count": len(files),
        "bytes": total_bytes,
        "examples": [p.name for p in files[:20]],
    }


def local_input_candidates(session_dir: Path, sandbox_path: str) -> list[Path]:
    value = clean_sandbox_path(sandbox_path)
    if not value:
        return []
    candidates: list[Path] = []
    prefixes = (
        ("/root/inputs/", "inputs"),
        ("/root/input/", "input"),
        ("/workspace/inputs/", "inputs"),
        ("/workspace/input/", "input"),
        ("inputs/", "inputs"),
        ("input/", "input"),
    )
    for prefix, local_dir in prefixes:
        if value.startswith(prefix):
            candidates.append(session_dir / local_dir / value[len(prefix):])
    name = Path(value).name
    if name and not value.startswith(("http://", "https://")):
        for local_dir in INPUT_DIR_NAMES:
            candidates.append(session_dir / local_dir / name)
        parts = Path(value).parts
        if len(parts) >= 2:
            parent = parts[-2]
            if re.match(r"\d{4}-\d{2}-\d{2}", parent):
                for local_dir in INPUT_DIR_NAMES:
                    candidates.append(session_dir / local_dir / f"upload_{parent}_{name}.zip")
    seen: set[str] = set()
    out: list[Path] = []
    for candidate in candidates:
        key = str(candidate)
        if key not in seen:
            seen.add(key)
            out.append(candidate)
    return out


def resolve_input_path(session_dir: Path, sandbox_path: str) -> Path | None:
    for candidate in local_input_candidates(session_dir, sandbox_path):
        if candidate.exists() and candidate.is_file():
            return candidate
    return None


def preflight_session(session_dir: Path) -> dict[str, Any]:
    history_path = session_dir / "history.jsonl"
    messages_path = session_dir / "messages.json"
    top_dirs = {p.name for p in session_dir.iterdir() if p.is_dir()} if session_dir.exists() else set()
    ignored_present = sorted(top_dirs & IGNORED_DIR_NAMES)
    input_stats = {name: shallow_dir_stats(session_dir / name) for name in INPUT_DIR_NAMES}
    output_stats = {name: shallow_dir_stats(session_dir / name) for name in OUTPUT_DIR_NAMES}

    history_lines = 0
    raw_unicode_escape_lines = 0
    decoded_messages = 0
    user_messages = 0
    sample_user_text = ""
    referenced_paths: list[str] = []

    if history_path.exists():
        for idx, obj, has_unicode_escape in iter_history_events(history_path):
            history_lines += 1
            raw_unicode_escape_lines += int(has_unicode_escape)
            msg = history_event_to_message(obj, idx)
            if msg is None:
                continue
            decoded_messages += 1
            content = str(msg.get("content") or "")
            for path in extract_sandbox_paths(content):
                if path not in referenced_paths:
                    referenced_paths.append(path)
            if msg.get("role") == "user":
                user_messages += 1
                if not sample_user_text and content.strip():
                    sample_user_text = content.strip()[:240]
    elif messages_path.exists():
        for msg in messages_from_messages_json(messages_path):
            decoded_messages += 1
            content = str(msg.get("content") or "")
            for path in extract_sandbox_paths(content):
                if path not in referenced_paths:
                    referenced_paths.append(path)
            if msg.get("role") == "user":
                user_messages += 1
                if not sample_user_text and content.strip():
                    sample_user_text = content.strip()[:240]

    resolved_inputs = []
    missing_inputs = []
    for path in referenced_paths:
        resolved = resolve_input_path(session_dir, path)
        if resolved is None:
            missing_inputs.append(path)
        else:
            resolved_inputs.append({"sandbox_path": path, "local_path": str(resolved), "bytes": resolved.stat().st_size})

    return {
        "session_id": session_dir.name,
        "path": str(session_dir),
        "exists": session_dir.exists(),
        "protocol_ok": bool(history_path.exists() or messages_path.exists()),
        "history_jsonl": {"exists": history_path.exists(), "bytes": history_path.stat().st_size if history_path.exists() else 0},
        "messages_json": {"exists": messages_path.exists(), "bytes": messages_path.stat().st_size if messages_path.exists() else 0},
        "input_dirs": input_stats,
        "output_dirs": output_stats,
        "ignored_runtime_dirs_present": ignored_present,
        "history_lines": history_lines,
        "raw_unicode_escape_lines": raw_unicode_escape_lines,
        "decoded_messages": decoded_messages,
        "user_messages": user_messages,
        "decoded_user_text_preview": sample_user_text,
        "referenced_input_paths": referenced_paths,
        "resolved_referenced_inputs": resolved_inputs,
        "missing_referenced_inputs": missing_inputs,
    }
