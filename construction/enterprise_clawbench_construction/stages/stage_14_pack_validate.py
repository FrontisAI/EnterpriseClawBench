from __future__ import annotations

from typing import Any

from ..config import run_dir
from ..io_utils import read_json, write_json, write_jsonl
from ..manifest import StageRecorder


def stage_14_pack_validate(cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    root = run_dir(cfg)
    pack_dir = root / "13_pack_writer" / str(cfg["pack"].get("name") or "task_pack")
    with StageRecorder(root, "14_pack_validate", cfg, force=force) as rec:
        rec.add_input(root / "13_pack_writer" / "summary.json")
        issues = []
        task_dirs = [p for p in sorted(pack_dir.iterdir()) if p.is_dir()] if pack_dir.exists() else []
        for task_dir in task_dirs:
            for name in ("prompt.md", "metadata.json", "rules.json", "rubric.json", "fixture_manifest.json"):
                if not (task_dir / name).exists():
                    issues.append({"task_dir": task_dir.name, "issue": "missing_required_file", "file": name})
            prompt = (task_dir / "prompt.md").read_text(encoding="utf-8", errors="replace") if (task_dir / "prompt.md").exists() else ""
            if "/hpc_data/" in prompt or "/root/" in prompt:
                issues.append({"task_dir": task_dir.name, "issue": "absolute_path_leaked_in_prompt"})
            rubric = read_json(task_dir / "rubric.json", {}) if (task_dir / "rubric.json").exists() else {}
            dims = rubric.get("dimensions") or []
            if [item.get("id") for item in dims] != [
                "grounded_accuracy",
                "task_relevance",
                "substantive_depth",
                "practical_utility",
                "communication_quality",
            ]:
                issues.append({"task_dir": task_dir.name, "issue": "semantic_rubric_not_five_dimension"})
            manifest = read_json(task_dir / "fixture_manifest.json", []) if (task_dir / "fixture_manifest.json").exists() else []
            for item in manifest:
                rel = item.get("pack_relative_path")
                if item.get("status") == "copied" and rel and not (task_dir / rel).exists():
                    issues.append({"task_dir": task_dir.name, "issue": "fixture_manifest_points_to_missing_file", "path": rel})
        summary = {"task_dirs": len(task_dirs), "issues": len(issues), "issue_examples": issues[:20]}
        write_json(rec.stage_dir / "validation_summary.json", summary)
        write_jsonl(rec.stage_dir / "validation_issues.jsonl", issues)
        rec.add_output(rec.stage_dir / "validation_summary.json")
        return rec.complete(summary)
