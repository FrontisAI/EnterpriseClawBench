from __future__ import annotations

from pathlib import Path
from typing import Any

from ..session_protocol import local_input_candidates


def source_session_id(row: dict[str, Any]) -> str:
    source = row.get("source") or {}
    return str(source.get("session_id") or row.get("source_session_id") or str(row.get("instance_id") or "").split("_", 1)[0])


def fixture_candidate_paths(row: dict[str, Any], raw_root: Path, declared: str) -> list[Path]:
    raw = str(declared or "").strip()
    candidates: list[Path] = []
    if raw:
        path = Path(raw)
        if path.is_absolute():
            candidates.append(path)
    session_id = source_session_id(row)
    if raw and session_id:
        candidates.extend(local_input_candidates(raw_root / session_id, raw))
    return candidates


def resolve_instance_fixtures(instance: dict[str, Any], raw_root: Path) -> dict[str, Any]:
    resolved: list[dict[str, Any]] = []
    missing: list[str] = []
    external: list[str] = []
    total_bytes = 0
    for fixture in instance.get("fixtures") or []:
        declared = str(
            fixture.get("source_path")
            or fixture.get("target_path")
            or fixture.get("agent_visible_path")
            or ""
        ).strip()
        if not declared:
            missing.append("")
            continue
        if declared.startswith(("http://", "https://")):
            external.append(declared)
            continue
        found: Path | None = None
        for candidate in fixture_candidate_paths(instance, raw_root, declared):
            if candidate.exists() and candidate.is_file():
                found = candidate
                break
        if found is None:
            missing.append(declared)
            continue
        size = found.stat().st_size
        total_bytes += size
        resolved.append({
            **fixture,
            "source_path": str(found),
            "raw_source_path": str(found),
            "bytes": size,
        })
    return {
        "fixtures": resolved,
        "missing": missing,
        "external": external,
        "total_bytes": total_bytes,
    }
