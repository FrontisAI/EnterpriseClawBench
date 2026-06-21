from __future__ import annotations

from collections import Counter
from typing import Any

from ..config import run_dir
from ..construction_core.role_skill_taxonomy import classify_role_skill_subclass
from ..io_utils import count_jsonl, read_jsonl, write_json, write_jsonl
from ..manifest import StageRecorder


def stage_08_skill_subclass(cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    root = run_dir(cfg)
    src = root / "07_taxonomy" / "taxonomy_assigned.jsonl"
    with StageRecorder(root, "08_skill_subclass", cfg, force=force) as rec:
        rec.add_input(src)
        rows = []
        dist = Counter()
        for row in read_jsonl(src):
            subclass = classify_role_skill_subclass(row)
            out = {**row, **_legacy_aliases(subclass), **subclass}
            rows.append(out)
            dist[subclass["skill_subclass"]] += 1
        out_path = rec.stage_dir / "subclass_assigned.jsonl"
        write_jsonl(out_path, rows)
        summary = {
            "input": count_jsonl(src),
            "output": len(rows),
            "classification_basis": "role-local skill-route similarity; subclasses group tasks solvable by a similar reusable skill bundle",
            "subclass_dist": dict(dist.most_common()),
        }
        write_json(rec.stage_dir / "summary.json", summary)
        rec.add_output(out_path)
        rec.add_output(rec.stage_dir / "summary.json")
        return rec.complete(summary)


def _legacy_aliases(subclass: dict[str, Any]) -> dict[str, str]:
    role_class = str(subclass.get("role_class") or "uncertain_or_other")
    skill_subclass = str(subclass.get("skill_subclass") or "general_task")
    return {
        "subclass_id": f"{role_class}__{skill_subclass}",
        "subclass_name": str(subclass.get("skill_subclass_name") or skill_subclass.replace("_", " ")),
        "skill_route": str(subclass.get("skill_route_summary") or ""),
    }
