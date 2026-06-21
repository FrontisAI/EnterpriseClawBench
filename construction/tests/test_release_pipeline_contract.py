from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from enterprise_clawbench_construction.evidence.multimodal_prepare import prepare_input_evidence
from enterprise_clawbench_construction.io_utils import write_json
from enterprise_clawbench_construction.construction_core.taxonomy import BIG_CLASS_DEFINITIONS
from enterprise_clawbench_construction.construction_core.role_skill_taxonomy import ROLE_SKILL_SUBCLASSES
from enterprise_clawbench_construction.stages import STAGE_ORDER
from enterprise_clawbench_construction.stages import run_all
from enterprise_clawbench_construction.stages.stage_08_skill_subclass import stage_08_skill_subclass
from enterprise_clawbench_construction.stages.stage_10_rules import stage_10_rules
from enterprise_clawbench_construction.stages.stage_11_semantic_rubric import stage_11_semantic_rubric


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(json.dumps(row, ensure_ascii=False) for row in rows) + "\n", encoding="utf-8")


class ReleasePipelineContractTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="ecb_release_contract_"))
        self.cfg = {
            "run": {"run_dir": str(self.tmp)},
            "_config_path": "unit-test.yaml",
            "input": {"raw_session_dir": str(self.tmp / "raw_sessions")},
            "mechanical": {"progress_every": 0},
            "llm": {
                "enabled": True,
                "api_key_env": "ECB_TEST_API_KEY",
                "base_url": "https://example.invalid/v1",
                "workers": 1,
                "max_attempts": 1,
                "timeout": 1,
            },
            "rules_rubrics": {
                "model": "test-model",
                "workers": 1,
                "timeout": 1,
                "max_attempts": 1,
                "allow_failures": False,
                "dry_run": True,
            },
            "semantic_rubric": {
                "model": "test-model",
                "workers": 1,
                "timeout": 1,
                "max_attempts": 1,
                "dry_run": True,
            },
            "selection": {"max_tasks": None},
            "pack": {"name": "pack"},
        }

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_stage_order_splits_rules_rubric_and_includes_subclass(self) -> None:
        self.assertIn("08_skill_subclass", STAGE_ORDER)
        self.assertIn("10_rules", STAGE_ORDER)
        self.assertIn("11_semantic_rubric", STAGE_ORDER)
        self.assertNotIn("09_rules_rubrics", STAGE_ORDER)
        self.assertLess(STAGE_ORDER.index("10_rules"), STAGE_ORDER.index("11_semantic_rubric"))

    def test_run_all_resumes_from_first_incomplete_stage(self) -> None:
        run_root = self.tmp / "resume_run"
        cfg = {"run": {"run_dir": str(run_root)}, "input": {"raw_session_dir": str(self.tmp / "raw")}}
        for stage in ("00_inventory", "01_extract_turns"):
            write_json(run_root / stage / "_stage_manifest.json", {"stage": stage, "status": "completed", "summary": {"ok": True}})

        calls: list[tuple[str, bool]] = []

        def fake_run_stage(stage: str, cfg_arg: dict, *, force: bool = False) -> dict:
            calls.append((stage, force))
            write_json(run_root / stage / "_stage_manifest.json", {"stage": stage, "status": "completed"})
            return {"stage": stage, "status": "completed", "force": force}

        with patch("enterprise_clawbench_construction.stages.run_stage", side_effect=fake_run_stage):
            results = run_all(cfg, to_stage="03_mechanical_checks")

        self.assertEqual([row["status"] for row in results[:2]], ["skipped_completed", "skipped_completed"])
        self.assertEqual(calls, [("02_segment_instances", False), ("03_mechanical_checks", True)])

    def test_rules_stage_does_not_write_semantic_rubric(self) -> None:
        write_jsonl(
            self.tmp / "09_deliverables" / "deliverables.jsonl",
            [
                {
                    "task_id": "fb-test_i0001",
                    "instance_id": "test_i0001",
                    "benchmark_prompt": "请写一份项目复盘报告。",
                    "expected_outputs": [{"type": "markdown", "required": True, "min_count": 1, "max_count": 1}],
                }
            ],
        )
        stage_10_rules(self.cfg, force=True)
        rows = [
            json.loads(line)
            for line in (self.tmp / "10_rules" / "tasks_with_rules.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        self.assertEqual(len(rows), 1)
        self.assertNotIn("semantic_rubric", rows[0])
        self.assertTrue(((rows[0].get("evaluation") or {}).get("rule_based") or []))

    def test_semantic_rubric_stage_adds_five_dimensions_and_evidence(self) -> None:
        raw = self.tmp / "raw_sessions" / "s001" / "inputs"
        raw.mkdir(parents=True)
        html = raw / "dashboard.html"
        html.write_text("<html><body><h1>Dashboard</h1><p>hello</p></body></html>", encoding="utf-8")
        write_jsonl(
            self.tmp / "10_rules" / "tasks_with_rules.jsonl",
            [
                {
                    "task_id": "fb-s001_i0001",
                    "instance_id": "s001_i0001",
                    "benchmark_prompt": "请根据输入页面生成业务总结。",
                    "source": {"session_id": "s001"},
                    "fixtures": [{"source_path": "/root/inputs/dashboard.html", "target_path": "inputs/dashboard.html"}],
                    "evaluation": {"rule_based": []},
                }
            ],
        )
        stage_11_semantic_rubric(self.cfg, force=True)
        rows = [
            json.loads(line)
            for line in (self.tmp / "11_semantic_rubric" / "eval_tasks.ready.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        dims = rows[0]["semantic_rubric"]["dimensions"]
        self.assertEqual([item["id"] for item in dims], [
            "grounded_accuracy",
            "task_relevance",
            "substantive_depth",
            "practical_utility",
            "communication_quality",
        ])
        evidence = json.loads((self.tmp / "11_semantic_rubric" / "prepared_input_evidence" / "fb-s001_i0001.json").read_text(encoding="utf-8"))
        self.assertEqual(evidence["files"][0]["evidence_route"], "html_playwright")

    def test_skill_subclass_stage_adds_subclass_fields(self) -> None:
        write_jsonl(
            self.tmp / "07_taxonomy" / "taxonomy_assigned.jsonl",
            [
                {"task_id": "fb-a", "instance_id": "a", "benchmark_prompt": "请整理技术故障排查报告", "big_class": "engineering_it_systems"},
                {"task_id": "fb-b", "instance_id": "b", "benchmark_prompt": "请分析客户续约策略", "big_class": "sales_bd_customer_success"},
            ],
        )
        stage_08_skill_subclass(self.cfg, force=True)
        rows = [
            json.loads(line)
            for line in (self.tmp / "08_skill_subclass" / "subclass_assigned.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        self.assertTrue(all(row.get("subclass_id") for row in rows))
        self.assertTrue(all(row.get("subclass_name") for row in rows))
        self.assertTrue(all(row.get("skill_route") for row in rows))

    def test_big_class_taxonomy_is_enterprise_role_function_based(self) -> None:
        self.assertIn("product_project_delivery", BIG_CLASS_DEFINITIONS)
        self.assertIn("产品、项目、交付", BIG_CLASS_DEFINITIONS["product_project_delivery"])
        self.assertIn("sales_bd_customer_success", BIG_CLASS_DEFINITIONS)
        self.assertNotIn("document_knowledge_processing", BIG_CLASS_DEFINITIONS)
        self.assertNotIn("digital_visual_presentation_delivery", BIG_CLASS_DEFINITIONS)

    def test_skill_subclass_uses_source_role_skill_routes(self) -> None:
        self.assertIn("product_project_delivery", ROLE_SKILL_SUBCLASSES)
        self.assertIn("product__artifact_presentation_delivery", ROLE_SKILL_SUBCLASSES["product_project_delivery"])
        write_jsonl(
            self.tmp / "07_taxonomy" / "taxonomy_assigned.jsonl",
            [
                {
                    "task_id": "fb-product",
                    "instance_id": "product_i0001",
                    "benchmark_prompt": "请根据产品方案生成一个HTML汇报页面，用于客户项目交付展示。",
                    "big_class": "product_project_delivery",
                    "taxonomy_assignment": {"confidence": 0.9, "evidence_used": ["prompt"]},
                }
            ],
        )
        stage_08_skill_subclass(self.cfg, force=True)
        rows = [
            json.loads(line)
            for line in (self.tmp / "08_skill_subclass" / "subclass_assigned.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        self.assertEqual(rows[0]["role_class"], "product_project_delivery")
        self.assertEqual(rows[0]["skill_subclass"], "product__artifact_presentation_delivery")
        self.assertEqual(rows[0]["skill_subclass_name"], "交付物/PPT/页面/可视化")
        self.assertIn("artifact_generation", rows[0]["skill_route_summary"])
        self.assertIn("交付物", rows[0]["subclass_definition"])


if __name__ == "__main__":
    unittest.main()
