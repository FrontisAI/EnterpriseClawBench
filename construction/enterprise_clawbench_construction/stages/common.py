from __future__ import annotations

from pathlib import Path
from typing import Any

from ..io_utils import safe_name, write_json
from ..manifest import now_iso
from ..session_protocol import local_input_candidates

def mechanical_work_dir(root: Path) -> Path:
    return root / "_mechanical_work"


def record_llm_error(
    stage_dir: Path,
    stage_name: str,
    exc: BaseException | str,
    *,
    context: dict[str, Any] | None = None,
) -> None:
    if isinstance(exc, BaseException):
        error = f"{type(exc).__name__}: {exc}"
    else:
        error = str(exc)
    write_json(
        stage_dir / "llm_error.json",
        {
            "stage": stage_name,
            "failed_at": now_iso(),
            "error": error,
            "context": context or {},
        },
    )


def clear_llm_error(stage_dir: Path) -> None:
    path = stage_dir / "llm_error.json"
    if path.exists():
        path.unlink()


def require_llm_enabled(cfg: dict[str, Any], stage_dir: Path, stage_name: str) -> None:
    if not (cfg.get("llm") or {}).get("enabled"):
        exc = RuntimeError(f"{stage_name} requires llm.enabled=true")
        record_llm_error(stage_dir, stage_name, exc, context={"reason": "llm_disabled"})
        raise exc


def task_id_for(row: dict[str, Any]) -> str:
    existing = row.get("task_id") or row.get("benchmark_id")
    if existing:
        return str(existing)
    iid = str(row.get("instance_id") or "unknown")
    return f"fb-{iid}"


def source_session_id(row: dict[str, Any]) -> str:
    source = row.get("source") or {}
    return str(source.get("session_id") or str(row.get("source_session_id") or str(row.get("instance_id") or "").split("_", 1)[0]))


def prompt_from_row(row: dict[str, Any]) -> str:
    cleaning = row.get("cleaning") or {}
    self_contain = cleaning.get("self_contain") or {}
    for value in (
        row.get("agent_prompt"),
        row.get("benchmark_prompt"),
        self_contain.get("rewritten_prompt"),
    ):
        if isinstance(value, str) and value.strip():
            return value.strip()
    messages = row.get("user_messages") or []
    if isinstance(messages, list):
        return "\n\n".join(str(item) for item in messages if str(item).strip()).strip()
    return str(messages or "").strip()


def fixture_paths_for(row: dict[str, Any]) -> list[str]:
    paths: list[str] = []
    for item in row.get("input_fixture_paths") or []:
        if str(item).strip() not in paths:
            paths.append(str(item).strip())
    for fx in row.get("fixtures") or []:
        for key in ("target_path", "source_path", "agent_visible_path"):
            value = str(fx.get(key) or "").strip()
            if value and value not in paths:
                paths.append(value)
    fixture = ((row.get("cleaning") or {}).get("fixture") or {})
    for item in fixture.get("resolved_files") or []:
        value = str(item.get("declared_path") or item.get("raw_source_path") or "").strip()
        if value and value not in paths:
            paths.append(value)
    return paths


def local_fixture_candidates(row: dict[str, Any], cfg: dict[str, Any], sandbox_path: str) -> list[Path]:
    source_session = source_session_id(row)
    raw_session_dir = ((cfg.get("input") or {}).get("raw_session_dir") or "").strip()
    if not source_session or not raw_session_dir or not sandbox_path:
        return []
    return local_input_candidates(Path(raw_session_dir) / source_session, sandbox_path)


def resolved_fixture_files(row: dict[str, Any], cfg: dict[str, Any]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for fx in row.get("fixtures") or []:
        src = str(fx.get("local_source_path") or fx.get("raw_source_path") or fx.get("source_path") or "").strip()
        target = str(fx.get("target_path") or "").strip() or f"inputs/{Path(src).name}"
        candidates = [Path(src)] if src else []
        candidates.extend(local_fixture_candidates(row, cfg, src))
        for candidate in candidates:
            if candidate.exists():
                out.append({
                    "source_path": str(candidate),
                    "target_path": target,
                    "type": fx.get("type"),
                    "bytes": candidate.stat().st_size,
                    "declared_source_path": src,
                })
                break
    fixture = ((row.get("cleaning") or {}).get("fixture") or {})
    for idx, item in enumerate(fixture.get("resolved_files") or [], 1):
        src = str(item.get("raw_source_path") or item.get("source_path") or "").strip()
        if not src or not Path(src).exists():
            continue
        declared = str(item.get("declared_path") or "").strip()
        target = declared if declared.startswith("inputs/") else f"inputs/{Path(declared or src).name}"
        record = {"source_path": src, "target_path": target, "bytes": Path(src).stat().st_size}
        if record not in out:
            out.append(record)
    return out


def normalize_segmented_instance(inst: dict[str, Any], turns_by_id: dict[str, dict[str, Any]] | None = None) -> dict[str, Any]:
    turns_by_id = turns_by_id or {}
    first_turn = turns_by_id.get(str((inst.get("turn_ids") or [""])[0]), {})
    last_turn = turns_by_id.get(str((inst.get("turn_ids") or [""])[-1]), {})
    input_files = inst.get("input_files") or []
    output_files = inst.get("final_output_files") or inst.get("output_files") or []
    fixtures = []
    for idx, path in enumerate(input_files, 1):
        if not path:
            continue
        fixtures.append({
            "id": f"input_{idx:03d}",
            "role": "input",
            "source_path": str(path),
            "target_path": f"inputs/{Path(str(path)).name}",
            "type": Path(str(path)).suffix.lower().lstrip(".") or "file",
        })
    expected_artifacts = []
    for idx, path in enumerate(output_files, 1):
        if not path:
            continue
        expected_artifacts.append({
            "id": f"output_{idx:03d}",
            "path": str(path).replace("/root/", ""),
            "source_path": str(path),
            "type": Path(str(path)).suffix.lower().lstrip(".") or "file",
            "binding": "trace_output",
        })
    iid = str(inst.get("instance_id"))
    sid = str(inst.get("session_id") or first_turn.get("session_id") or inst.get("trace_id") or iid.split("_", 1)[0])
    return {
        "benchmark_id": f"fb-{iid}",
        "instance_id": iid,
        "business_task": None,
        "intent_zh": None,
        "source": {
            "session_id": sid,
            "trace_id": inst.get("trace_id") or sid,
            "user_id": inst.get("user_id") or first_turn.get("user_id"),
            "user_kind": inst.get("user_kind") or first_turn.get("user_kind"),
            "display_name": inst.get("display_name") or first_turn.get("display_name"),
            "started_at": inst.get("started_at"),
            "ended_at": inst.get("ended_at") or last_turn.get("user_ts"),
            "duration_sec": inst.get("duration_sec_user_only") if inst.get("duration_sec_user_only") is not None else last_turn.get("duration_sec"),
            "turn_ids": inst.get("turn_ids") or [],
            "n_turns": inst.get("n_turns"),
        },
        "user_messages": inst.get("user_texts") or [],
        "tools_used_in_source": inst.get("tools_used") or {},
        "n_tool_calls_in_source": inst.get("n_tool_calls") or 0,
        "n_errors_in_source": inst.get("n_errors") or 0,
        "fixtures": fixtures,
        "expected_artifacts": expected_artifacts,
        "expected_artifact_type": expected_artifacts[0]["type"] if expected_artifacts else "none",
        "reference_output": inst.get("final_text") or "",
    }


def infer_output_type(row: dict[str, Any]) -> str:
    for item in row.get("expected_artifacts") or []:
        if item.get("type"):
            return str(item["type"])
        path = str(item.get("path") or item.get("source_path") or "")
        suffix = Path(path).suffix.lower().strip(".")
        if suffix:
            return {"md": "markdown", "xlsx": "spreadsheet", "xls": "spreadsheet", "pptx": "presentation", "ppt": "presentation"}.get(suffix, suffix)
    kind = str(row.get("expected_artifact_type") or "").strip().lower()
    if kind and kind not in {"none", "null"}:
        return kind
    prompt = prompt_from_row(row).lower()
    if any(token in prompt for token in ("ppt", "幻灯片", "presentation")):
        return "presentation"
    if any(token in prompt for token in ("excel", "xlsx", "表格", "spreadsheet")):
        return "spreadsheet"
    if any(token in prompt for token in ("html", "网页", "页面")):
        return "html"
    if any(token in prompt for token in ("markdown", ".md", "报告", "文档")):
        return "markdown"
    return "none"


def rubric_payload(row: dict[str, Any]) -> dict[str, Any]:
    existing = row.get("semantic_rubric")
    if isinstance(existing, dict) and existing.get("dimensions"):
        return existing
    raise ValueError(f"missing semantic_rubric for task {task_id_for(row)}; run stage_11_semantic_rubric first")
