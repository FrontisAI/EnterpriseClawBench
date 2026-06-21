from __future__ import annotations

import json
import os
import time
from pathlib import Path
from typing import Any

from .task_io import write_json


def _json_safe(value: Any, depth: int = 0) -> Any:
    if depth > 8:
        return str(value)
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, dict):
        return {str(k): _json_safe(v, depth + 1) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_safe(v, depth + 1) for v in value]
    if hasattr(value, "model_dump"):
        try:
            return _json_safe(value.model_dump(), depth + 1)
        except Exception:
            pass
    if hasattr(value, "__dict__"):
        try:
            return _json_safe(vars(value), depth + 1)
        except Exception:
            pass
    return str(value)


def _safe_int(value: Any) -> int:
    try:
        return int(value or 0)
    except (TypeError, ValueError):
        return 0


def normalize_usage(usage: dict[str, Any]) -> dict[str, int]:
    input_tokens = _safe_int(usage.get("input_tokens") or usage.get("prompt_tokens") or usage.get("input"))
    output_tokens = _safe_int(usage.get("output_tokens") or usage.get("completion_tokens") or usage.get("output"))
    cache_creation = _safe_int(usage.get("cache_creation_input_tokens") or usage.get("cacheWrite"))
    cache_read = _safe_int(usage.get("cache_read_input_tokens") or usage.get("cacheRead"))
    total = _safe_int(usage.get("total_tokens") or usage.get("totalTokens"))
    if not total:
        total = input_tokens + output_tokens + cache_creation + cache_read
    return {
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "cache_creation_input_tokens": cache_creation,
        "cache_read_input_tokens": cache_read,
        "total_tokens": total,
    }


def add_usage(left: dict[str, int], right: dict[str, int]) -> dict[str, int]:
    keys = {"input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "total_tokens"}
    return {key: _safe_int(left.get(key)) + _safe_int(right.get(key)) for key in keys}


def usage_from_messages(messages: Any) -> dict[str, Any]:
    totals = normalize_usage({})
    entries: list[dict[str, Any]] = []
    if not isinstance(messages, list):
        messages = []
    for idx, msg in enumerate(messages):
        if not isinstance(msg, dict) or not isinstance(msg.get("usage"), dict):
            continue
        normalized = normalize_usage(msg["usage"])
        totals = add_usage(totals, normalized)
        entries.append({"message_index": idx, "role": msg.get("role"), "model": msg.get("model"), "normalized": normalized})
    return {"source": "sdk_reply.messages", "usage_entry_count": len(entries), "totals": totals, "entries": entries}


def parse_history_usage(history_path: Path, out_path: Path) -> dict[str, Any]:
    totals = normalize_usage({})
    entries: list[dict[str, Any]] = []
    if history_path.exists():
        with history_path.open(encoding="utf-8", errors="replace") as f:
            for line_index, line in enumerate(f, 1):
                if not line.strip():
                    continue
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    continue
                candidates: list[dict[str, Any]] = []
                if isinstance(obj, dict) and isinstance(obj.get("usage"), dict):
                    candidates.append(obj)
                message = obj.get("message") if isinstance(obj, dict) else None
                if isinstance(message, dict) and isinstance(message.get("usage"), dict):
                    candidates.append(message)
                messages = obj.get("messages") if isinstance(obj, dict) else None
                if isinstance(messages, list):
                    candidates.extend(msg for msg in messages if isinstance(msg, dict) and isinstance(msg.get("usage"), dict))
                for item in candidates:
                    normalized = normalize_usage(item.get("usage") or {})
                    totals = add_usage(totals, normalized)
                    entries.append({
                        "line_index": line_index,
                        "role": item.get("role"),
                        "model": item.get("model"),
                        "normalized": normalized,
                    })
    summary = {"source": str(history_path), "usage_entry_count": len(entries), "totals": totals, "entries": entries}
    write_json(out_path, summary)
    return summary


def final_text(stdout: str) -> str:
    text = str(stdout or "")
    marker = "__FINAL__:"
    idx = text.rfind(marker)
    if idx < 0:
        return text.strip()
    final = text[idx + len(marker):]
    usage_idx = final.find("\n__USAGE__:")
    if usage_idx >= 0:
        final = final[:usage_idx]
    return final.strip()


def chat_extra_fields(agent: str, model: str, image_paths: list[str]) -> dict[str, Any]:
    fields: dict[str, Any] = {}
    if str(agent).lower() == "deepagents" and str(model).lower().startswith("kimi-"):
        fields["extra_body"] = {"thinking": {"type": "disabled"}}
    if image_paths:
        fields["images"] = image_paths
    return fields


class OpenSandboxClient:
    def __init__(
        self,
        *,
        agent: str,
        model: str,
        base_url: str | None,
        api_key_env: str | None,
        timeout: float,
        chat_timeout: float,
        memory: str | None = None,
        cpu: str | None = None,
        chat_cls: Any | None = None,
    ) -> None:
        if chat_cls is None:
            try:
                from sandbox_sdk import SandboxChat
            except Exception as exc:  # pragma: no cover - depends on local SDK installation
                raise RuntimeError("sandbox_sdk is not importable in the active Python environment") from exc
            chat_cls = SandboxChat
        kwargs: dict[str, Any] = {
            "agent": agent,
            "model": model,
            "timeout": timeout,
            "chat_timeout": chat_timeout,
        }
        if base_url:
            kwargs["base_url"] = base_url
        if api_key_env:
            kwargs["api_key"] = os.environ.get(api_key_env)
        if memory:
            kwargs["memory"] = memory
        if cpu:
            kwargs["cpu"] = cpu
        self.chat = chat_cls(**kwargs)

    @property
    def sandbox_id(self) -> str | None:
        return getattr(self.chat, "sandbox_id", None)

    def upload(self, local_path: str, remote_path: str) -> dict[str, Any]:
        result = self.chat.upload(local_path, remote_path)
        path = Path(local_path)
        return {"local_path": local_path, "remote_path": remote_path, "bytes": int(getattr(result, "size", 0) or path.stat().st_size)}

    def run_chat(self, prompt: str, *, extra_fields: dict[str, Any]) -> dict[str, Any]:
        started = time.time()
        reply = self.chat.chat(prompt, **extra_fields)
        raw = {
            "text": getattr(reply, "text", None),
            "stdout": getattr(reply, "stdout", None),
            "stderr": getattr(reply, "stderr", None),
            "exit_code": getattr(reply, "exit_code", None),
            "model": getattr(reply, "model", None),
            "session_id": getattr(reply, "session_id", None),
            "turn_id": getattr(reply, "turn_id", None),
            "source": getattr(reply, "source", None),
            "messages": getattr(reply, "messages", None),
        }
        raw = _json_safe(raw)
        text = final_text(str(raw.get("text") or raw.get("stdout") or ""))
        return {
            "text": text,
            "exit_code": raw.get("exit_code"),
            "error": raw.get("stderr"),
            "model": raw.get("model"),
            "session_id": raw.get("session_id"),
            "turn_id": raw.get("turn_id"),
            "source": raw.get("source"),
            "elapsed_sec": time.time() - started,
            "usage": usage_from_messages(raw.get("messages")),
            "raw_reply": raw,
        }

    def download_tree(self, remote_root: str, local_root: Path, *, max_depth: int) -> dict[str, Any]:
        local_root.mkdir(parents=True, exist_ok=True)
        try:
            nodes = self.chat.list_files(remote_root, max_depth=max_depth)
            list_error = None
        except Exception as exc:
            nodes = []
            list_error = f"{type(exc).__name__}: {exc}"
        files: list[dict[str, Any]] = []
        errors: list[dict[str, Any]] = []
        total = 0
        root = remote_root.rstrip("/")
        for node in nodes:
            node_type = str(getattr(node, "type", "") or "").lower()
            remote = str(getattr(node, "path", "") or "")
            if node_type not in {"file", "regular"}:
                continue
            rel = remote[len(root) + 1:] if remote.startswith(root + "/") else Path(remote).name
            rel_path = Path(rel)
            if rel_path.is_absolute() or ".." in rel_path.parts:
                rel_path = Path(Path(remote).name or "downloaded_file")
            local = local_root / rel_path
            try:
                result = self.chat.download(remote, str(local))
                size = int(getattr(result, "size", 0) or local.stat().st_size)
                total += size
                files.append({"path": rel_path.as_posix(), "remote_path": remote, "bytes": size})
            except Exception as exc:
                errors.append({"remote_path": remote, "error": f"{type(exc).__name__}: {exc}"})
        return {
            "remote_root": remote_root,
            "local_root": str(local_root),
            "list_error": list_error,
            "listed_count": len(nodes),
            "file_count": len(files),
            "total_bytes": total,
            "files": files,
            "errors": errors,
            "error_count": len(errors),
        }

    def download_history(self, agent: str, case_dir: Path) -> dict[str, Any]:
        history = case_dir / "history.jsonl"
        remote = f"/workspace/.chat/{agent}/history.jsonl"
        try:
            result = self.chat.download(remote, str(history))
            return {"attempted": True, "status": "completed", "remote_path": remote, "path": str(history), "bytes": int(getattr(result, "size", 0) or history.stat().st_size)}
        except Exception as exc:
            return {"attempted": True, "status": "failed", "remote_path": remote, "path": str(history), "error": f"{type(exc).__name__}: {exc}"}

    def close(self, *, kill: bool = True) -> dict[str, Any]:
        info = {"sandbox_id": self.sandbox_id, "kill_attempted": bool(kill), "kill_result": None, "kill_error": None, "close_error": None}
        if kill:
            kill_fn = getattr(self.chat, "kill", None)
            if callable(kill_fn):
                try:
                    info["kill_result"] = bool(kill_fn())
                except Exception as exc:
                    info["kill_result"] = False
                    info["kill_error"] = f"{type(exc).__name__}: {exc}"
            else:
                info["kill_result"] = False
                info["kill_error"] = "SandboxChat.kill is unavailable"
        close_fn = getattr(self.chat, "close", None)
        if callable(close_fn):
            try:
                close_fn()
            except Exception as exc:
                info["close_error"] = f"{type(exc).__name__}: {exc}"
        return info

