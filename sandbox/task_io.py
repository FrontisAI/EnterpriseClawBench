from __future__ import annotations

import json
import re
import shutil
from pathlib import Path
from typing import Any, Iterable


IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp"}
OUTPUT_ROOT = "/workspace/outputs"
INPUT_ROOT = "/workspace/inputs"


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            if line.strip():
                rows.append(json.loads(line))
    return rows


def append_jsonl(path: Path, row: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def write_jsonl(path: Path, rows: Iterable[dict[str, Any]]) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            n += 1
    return n


def safe_slug(value: str, fallback: str = "task") -> str:
    text = re.sub(r"[^A-Za-z0-9_.-]+", "_", str(value or "")).strip("._-")
    return text or fallback


def safe_remote_rel(value: str, fallback: str) -> str:
    raw = str(value or "").strip().lstrip("/")
    for prefix in ("inputs/", "workspace/inputs/"):
        if raw.startswith(prefix):
            raw = raw[len(prefix):]
    path = Path(raw)
    if not raw or path.is_absolute() or ".." in path.parts:
        return fallback
    return path.as_posix()


def clean_prompt_text(text: str) -> str:
    chars: list[str] = []
    for ch in str(text or ""):
        code = ord(ch)
        if 0xD800 <= code <= 0xDFFF:
            continue
        if code > 0xFFFF:
            continue
        chars.append(ch)
    return "".join(chars)


def task_id(row: dict[str, Any]) -> str:
    return str(row.get("task_id") or row.get("instance_id") or "task")


def output_dir_for_task(row: dict[str, Any]) -> str:
    return f"{OUTPUT_ROOT}/{safe_slug(task_id(row))}"


def input_dir_for_task(row: dict[str, Any]) -> str:
    return f"{INPUT_ROOT}/{safe_slug(task_id(row))}"


def fixture_uploads(row: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    uploads: list[dict[str, Any]] = []
    missing: list[dict[str, Any]] = []
    input_dir = input_dir_for_task(row)
    for index, fixture in enumerate(row.get("fixtures") or [], 1):
        source = fixture.get("local_source_path") or fixture.get("source_path")
        if not source:
            missing.append({"fixture": fixture, "reason": "missing_source_path"})
            continue
        path = Path(str(source))
        if not path.is_file():
            missing.append({"fixture": fixture, "reason": "source_file_not_found", "source_path": str(source)})
            continue
        target_hint = str(fixture.get("target_path") or fixture.get("agent_visible_path") or path.name)
        remote_rel = safe_remote_rel(target_hint, path.name)
        uploads.append({
            "id": fixture.get("id") or f"input_{index:03d}",
            "local_path": str(path.resolve()),
            "remote_path": f"{input_dir.rstrip('/')}/{remote_rel}",
            "file_name": path.name,
            "bytes": path.stat().st_size,
            "type": fixture.get("type"),
        })
    return uploads, missing


def visual_image_paths(upload_records: list[dict[str, Any]], limit: int = 8) -> list[str]:
    paths: list[str] = []
    seen: set[str] = set()
    for item in upload_records:
        remote = str(item.get("remote_path") or "")
        if Path(remote).suffix.lower() not in IMAGE_SUFFIXES:
            continue
        if remote not in seen:
            seen.add(remote)
            paths.append(remote)
        if len(paths) >= limit:
            break
    return paths


def build_prompt(row: dict[str, Any], upload_records: list[dict[str, Any]]) -> str:
    prompt = str(row.get("agent_prompt") or row.get("prompt") or "").strip()
    out_dir = output_dir_for_task(row)
    in_dir = input_dir_for_task(row)
    requires_file = bool((row.get("runtime_contract") or {}).get("requires_file_output"))
    lines = [
        prompt,
        "",
        "## Runtime contract",
        "- You are running inside an open-sandbox workspace.",
        f"- Input files for this task are under `{in_dir}`.",
        f"- Final deliverable files for this task must be written under `{out_dir}`.",
        "- Use ASCII file names for files you create.",
        "- In your final reply, briefly summarize the work and list generated file paths.",
    ]
    if requires_file:
        lines.append("- This task requires file artifacts; do not only answer in chat.")
    if upload_records:
        lines.append("- Uploaded input files:")
        for item in upload_records:
            lines.append(f"  - `{item['remote_path']}`")
    else:
        lines.append("- No input files were uploaded for this task.")
    return clean_prompt_text("\n".join(lines).rstrip() + "\n")


def prepare_case_dir(out_dir: Path, row: dict[str, Any], *, clean_failed: bool = False) -> Path:
    case_dir = out_dir / task_id(row)
    if clean_failed and case_dir.exists():
        result_path = case_dir / "result.json"
        reusable = False
        if result_path.exists():
            try:
                reusable = read_json(result_path).get("status") == "completed"
            except Exception:
                reusable = False
        if not reusable:
            shutil.rmtree(case_dir)
    (case_dir / "artifacts").mkdir(parents=True, exist_ok=True)
    write_json(case_dir / "task.json", row)
    return case_dir


def completed_case_exists(case_dir: Path) -> bool:
    result_path = case_dir / "result.json"
    if not result_path.exists():
        return False
    try:
        return read_json(result_path).get("status") == "completed"
    except Exception:
        return False

