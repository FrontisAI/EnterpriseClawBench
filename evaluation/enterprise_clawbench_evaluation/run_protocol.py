from __future__ import annotations

from pathlib import Path
from typing import Any

from .io_utils import read_json, read_jsonl


def load_tasks(path: Path) -> dict[str, dict[str, Any]]:
    tasks = {}
    for row in read_jsonl(path):
        task_id = str(row.get("task_id") or "")
        if task_id:
            tasks[task_id] = row
    return tasks


def validate_case_dir(case_dir: Path) -> list[dict[str, str]]:
    issues: list[dict[str, str]] = []
    if not (case_dir / "response.txt").is_file():
        issues.append({"case_dir": str(case_dir), "reason": "missing_response_txt"})
    if not (case_dir / "artifacts").is_dir():
        issues.append({"case_dir": str(case_dir), "reason": "missing_artifacts_dir"})
    return issues


def iter_case_dirs(run_dir: Path) -> list[Path]:
    return sorted(p for p in run_dir.iterdir() if p.is_dir())


def task_for_case(case_dir: Path, tasks: dict[str, dict[str, Any]]) -> dict[str, Any] | None:
    local = case_dir / "task.json"
    if local.exists():
        return read_json(local)
    return tasks.get(case_dir.name)


def validate_run(run_dir: Path, tasks: dict[str, dict[str, Any]]) -> list[dict[str, str]]:
    issues: list[dict[str, str]] = []
    for case_dir in iter_case_dirs(run_dir):
        issues.extend(validate_case_dir(case_dir))
        if task_for_case(case_dir, tasks) is None:
            issues.append({"case_dir": str(case_dir), "reason": "task_not_found"})
    return issues
