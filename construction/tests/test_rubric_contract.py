from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path

from enterprise_clawbench_construction.construction_core import eval_task_enrichment
from enterprise_clawbench_construction.construction_core.kept_task_pack import write_task_pack_jsonl
from enterprise_clawbench_construction.stages.common import rubric_payload


class RubricContractTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="ecb_rubric_contract_"))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_enrichment_writes_unversioned_semantic_rubric(self) -> None:
        row = {
            "task_id": "fb-s001_i0001",
            "instance_id": "s001_i0001",
            "benchmark_prompt": "请根据会议记录整理一份会议纪要。",
            "input_fixture_paths": [],
        }
        enriched = eval_task_enrichment().enrich_one(
            row,
            api_key="unused",
            base_url="https://example.invalid/v1",
            model="unused",
            timeout=1,
            max_attempts=1,
            dry_run=True,
        )

        self.assertIn("semantic_rubric", enriched)
        self.assertNotIn("semantic_rubric_v3", enriched)
        self.assertEqual(
            [item["id"] for item in enriched["semantic_rubric"]["dimensions"]],
            [
                "grounded_accuracy",
                "task_relevance",
                "substantive_depth",
                "practical_utility",
                "communication_quality",
            ],
        )
        self.assertAlmostEqual(sum(item["weight"] for item in enriched["semantic_rubric"]["dimensions"]), 1.0)
        self.assertTrue(all(item.get("judge_guidance") for item in enriched["semantic_rubric"]["dimensions"]))
        self.assertEqual(rubric_payload(enriched), enriched["semantic_rubric"])

    def test_task_pack_export_uses_unversioned_semantic_rubric(self) -> None:
        task_dir = self.tmp / "pack" / "0001_fb-s001_i0001"
        task_dir.mkdir(parents=True)
        (task_dir / "prompt.md").write_text("# fb-s001_i0001\n\n请整理会议纪要。\n", encoding="utf-8")
        (task_dir / "metadata.json").write_text(
            json.dumps({"task_id": "fb-s001_i0001", "instance_id": "s001_i0001"}, ensure_ascii=False),
            encoding="utf-8",
        )
        (task_dir / "rules.json").write_text(json.dumps({"evaluation": {"rule_based": []}}, ensure_ascii=False), encoding="utf-8")
        rubric = {
            "id": "semantic_rubric",
            "dimensions": [
                {"id": "semantic_001", "name": "目标完成度", "description": "是否完成核心任务。", "weight": 1.0}
            ],
        }
        (task_dir / "rubric.json").write_text(json.dumps(rubric, ensure_ascii=False), encoding="utf-8")
        (task_dir / "fixture_manifest.json").write_text("[]\n", encoding="utf-8")

        out_path = self.tmp / "eval_tasks.jsonl"
        write_task_pack_jsonl(self.tmp / "pack", out_path)
        row = json.loads(out_path.read_text(encoding="utf-8").splitlines()[0])

        self.assertEqual(row["semantic_rubric"], rubric)
        self.assertNotIn("semantic_rubric_v3", row)


if __name__ == "__main__":
    unittest.main()
