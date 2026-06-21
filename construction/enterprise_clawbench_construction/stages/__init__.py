from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Callable

from ..config import run_dir
from ..manifest import now_iso
from .stage_00_inventory import stage_00_inventory
from .stage_01_extract_turns import stage_01_extract_turns
from .stage_02_segment_instances import stage_02_segment_instances
from .stage_03_mechanical_checks import stage_03_mechanical_checks
from .stage_04_mechanical_join import stage_04_mechanical_join
from .stage_05_self_contained import stage_05_self_contained
from .stage_06_prompt_rewrite import stage_06_prompt_rewrite
from .stage_07_taxonomy import stage_07_taxonomy
from .stage_08_skill_subclass import stage_08_skill_subclass
from .stage_09_deliverables import stage_09_deliverables
from .stage_10_rules import stage_10_rules
from .stage_11_semantic_rubric import stage_11_semantic_rubric
from .stage_12_candidate_selection import stage_12_candidate_selection
from .stage_13_pack_writer import stage_13_pack_writer
from .stage_14_pack_validate import stage_14_pack_validate
from .stage_15_export import stage_15_export

STAGE_ORDER = [
    "00_inventory",
    "01_extract_turns",
    "02_segment_instances",
    "03_mechanical_checks",
    "04_mechanical_join",
    "05_self_contained",
    "06_prompt_rewrite",
    "07_taxonomy",
    "08_skill_subclass",
    "09_deliverables",
    "10_rules",
    "11_semantic_rubric",
    "12_candidate_selection",
    "13_pack_writer",
    "14_pack_validate",
    "15_export",
]


STAGE_FUNCS: dict[str, Callable[[dict[str, Any]], dict[str, Any]]] = {
    "00_inventory": stage_00_inventory,
    "01_extract_turns": stage_01_extract_turns,
    "02_segment_instances": stage_02_segment_instances,
    "03_mechanical_checks": stage_03_mechanical_checks,
    "04_mechanical_join": stage_04_mechanical_join,
    "05_self_contained": stage_05_self_contained,
    "06_prompt_rewrite": stage_06_prompt_rewrite,
    "07_taxonomy": stage_07_taxonomy,
    "08_skill_subclass": stage_08_skill_subclass,
    "09_deliverables": stage_09_deliverables,
    "10_rules": stage_10_rules,
    "11_semantic_rubric": stage_11_semantic_rubric,
    "12_candidate_selection": stage_12_candidate_selection,
    "13_pack_writer": stage_13_pack_writer,
    "14_pack_validate": stage_14_pack_validate,
    "15_export": stage_15_export,
}


def run_stage(stage: str, cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    if stage not in STAGE_FUNCS:
        raise KeyError(f"unknown stage: {stage}")
    return STAGE_FUNCS[stage](cfg, force=force)


def stage_manifest_path(cfg: dict[str, Any], stage: str) -> Path:
    return run_dir(cfg) / stage / "_stage_manifest.json"


def stage_completed(cfg: dict[str, Any], stage: str) -> bool:
    path = stage_manifest_path(cfg, stage)
    if not path.exists():
        return False
    try:
        return json.loads(path.read_text(encoding="utf-8")).get("status") == "completed"
    except Exception:
        return False


def skipped_completed_stage(cfg: dict[str, Any], stage: str) -> dict[str, Any]:
    path = stage_manifest_path(cfg, stage)
    previous = {}
    if path.exists():
        try:
            previous = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            previous = {}
    return {
        "stage": stage,
        "status": "skipped_completed",
        "skipped_at": now_iso(),
        "manifest_path": str(path),
        "previous_completed_at": previous.get("completed_at"),
        "summary": previous.get("summary") or {},
    }


def run_all(
    cfg: dict[str, Any],
    *,
    force: bool = False,
    from_stage: str | None = None,
    to_stage: str | None = None,
) -> list[dict[str, Any]]:
    stages = STAGE_ORDER
    if from_stage:
        stages = stages[stages.index(from_stage):]
    if to_stage:
        stages = stages[: stages.index(to_stage) + 1]
    results = []
    if force:
        for stage in stages:
            results.append(run_stage(stage, cfg, force=True))
        return results

    first_incomplete = None
    for index, stage in enumerate(stages):
        if not stage_completed(cfg, stage):
            first_incomplete = index
            break
        results.append(skipped_completed_stage(cfg, stage))
    if first_incomplete is None:
        return results

    for offset, stage in enumerate(stages[first_incomplete:]):
        # Once a gap is found, downstream manifests may be stale. Rerun them
        # even if they exist so the resumed chain is internally consistent.
        results.append(run_stage(stage, cfg, force=offset > 0))
    return results


__all__ = [
    "STAGE_ORDER",
    "STAGE_FUNCS",
    "run_stage",
    "run_all",
    "stage_00_inventory",
    "stage_01_extract_turns",
    "stage_02_segment_instances",
    "stage_03_mechanical_checks",
    "stage_04_mechanical_join",
    "stage_05_self_contained",
    "stage_06_prompt_rewrite",
    "stage_07_taxonomy",
    "stage_08_skill_subclass",
    "stage_09_deliverables",
    "stage_10_rules",
    "stage_11_semantic_rubric",
    "stage_12_candidate_selection",
    "stage_13_pack_writer",
    "stage_14_pack_validate",
    "stage_15_export",
]
