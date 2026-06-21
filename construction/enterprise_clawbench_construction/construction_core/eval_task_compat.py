"""Runtime adapter for canonical minimal852 eval task rows."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict


def fixture_type_from_path(path: str) -> str:
    suffix = Path(str(path or "")).suffix.lower()
    if suffix in {".md", ".markdown", ".txt"}:
        return "markdown"
    if suffix in {".docx", ".doc"}:
        return "document"
    if suffix in {".xlsx", ".xls", ".csv", ".tsv"}:
        return "spreadsheet"
    if suffix in {".pptx", ".ppt"}:
        return "presentation"
    if suffix in {".pdf"}:
        return "pdf"
    if suffix in {".png", ".jpg", ".jpeg", ".webp", ".svg"}:
        return "image"
    return "file"


def input_fixture_records(row: Dict[str, Any]) -> list[Dict[str, Any]]:
    records = []
    seen = set()
    for idx, raw in enumerate(row.get("input_fixture_paths") or [], 1):
        path = str(raw or "").strip()
        if not path:
            continue
        if path in seen:
            continue
        seen.add(path)
        name = Path(path).name
        target_path = path if path.startswith("inputs/") else f"inputs/{name}"
        records.append({
            "id": f"input_{idx:03d}",
            "role": "input",
            "source_path": path,
            "target_path": target_path,
            "agent_visible_path": name,
            "type": fixture_type_from_path(path),
        })
    return records


def row_to_runtime_task(row: Dict[str, Any]) -> Dict[str, Any]:
    """Convert a minimal852 row to the internal task shape used at runtime."""
    if "agent_prompt" not in row or "evaluation" not in row:
        raise ValueError(
            "eval task rows must include agent_prompt and evaluation fields"
        )
    evaluation = row.get("evaluation") or {}
    fixtures = input_fixture_records(row)
    return {
        "id": row.get("task_id"),
        "task_yaml_version": "minimal852_runtime_v1",
        "title": row.get("business_task") or row.get("task_id"),
        "business_task": row.get("business_task"),
        "source_instance_id": row.get("instance_id"),
        "source_session_id": row.get("source_session_id"),
        "source_cluster": row.get("subclass_id"),
        "scenario_tag": row.get("subclass_id"),
        "domain": row.get("big_class"),
        "task_kind": None,
        "complexity_tier": None,
        "expected_artifact_type": "ready_jsonl_rules",
        "user_messages": [row.get("agent_prompt") or ""],
        "fixtures": fixtures or [],
        "expected_artifacts": [],
        "evaluation": {
            "rule_based": evaluation.get("rule_based") or [],
            "rubric": evaluation.get("rubric") or [],
        },
        "expected_skills": [],
    }
