from __future__ import annotations

from typing import Any

from ..config import run_dir
from ..construction_core.eval_task_enrichment import (
    build_agent_prompt,
    build_public_output_requirements,
    build_rule_based,
    build_runtime_contract,
    normalize_fixture_paths,
    normalize_output_contract,
)
from ..io_utils import count_jsonl, read_jsonl, write_json, write_jsonl
from ..manifest import StageRecorder


def stage_10_rules(cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    root = run_dir(cfg)
    src = root / "09_deliverables" / "deliverables.jsonl"
    with StageRecorder(root, "10_rules", cfg, force=force) as rec:
        rec.add_input(src)
        rows = []
        for row in read_jsonl(src):
            expected_outputs = normalize_output_contract(row.get("expected_outputs") or [])
            rules = build_rule_based(expected_outputs, str(row.get("benchmark_prompt") or ""))
            public_output_requirements = build_public_output_requirements(rules)
            fixtures = normalize_fixture_paths(row.get("input_fixture_paths") or [])
            rows.append({
                **row,
                "expected_outputs": expected_outputs,
                "fixtures": fixtures or row.get("fixtures") or [],
                "public_output_requirements": public_output_requirements,
                "agent_prompt": build_agent_prompt(str(row.get("benchmark_prompt") or ""), fixtures, public_output_requirements),
                "runtime_contract": build_runtime_contract(rules),
                "evaluation": {
                    **(row.get("evaluation") or {}),
                    "rule_based": rules,
                },
                "judge_config": {"artifact_digest": True},
            })
        out_path = rec.stage_dir / "tasks_with_rules.jsonl"
        write_jsonl(out_path, rows)
        summary = {"input": count_jsonl(src), "output": len(rows)}
        write_json(rec.stage_dir / "summary.json", summary)
        rec.add_output(out_path)
        rec.add_output(rec.stage_dir / "summary.json")
        return rec.complete(summary)
