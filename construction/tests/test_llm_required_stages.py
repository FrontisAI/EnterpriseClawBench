from __future__ import annotations

import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from enterprise_clawbench_construction.stages.stage_05_self_contained import stage_05_self_contained
from enterprise_clawbench_construction.stages.stage_06_prompt_rewrite import stage_06_prompt_rewrite
from enterprise_clawbench_construction.stages.stage_07_taxonomy import stage_07_taxonomy


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(json.dumps(row, ensure_ascii=False) for row in rows) + "\n", encoding="utf-8")


class LlmRequiredStagesTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="ecb_llm_stage_test_"))
        self.cfg = {
            "run": {"run_dir": str(self.tmp)},
            "_config_path": "unit-test.yaml",
            "mechanical": {"progress_every": 0},
            "llm": {
                "enabled": False,
                "api_key_env": "ECB_TEST_API_KEY",
                "base_url": "https://example.invalid/v1",
                "self_contain_model": "test-model",
                "big_class_model": "test-model",
                "workers": 1,
                "max_attempts": 1,
                "timeout": 1,
                "limit": None,
            },
        }

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_stage05_requires_llm_and_records_disabled_error(self) -> None:
        (self.tmp / "04_mechanical_join").mkdir(parents=True, exist_ok=True)
        write_jsonl(self.tmp / "04_mechanical_join" / "mechanical_usable.jsonl", [{"instance_id": "s001_i0001"}])

        with self.assertRaises(RuntimeError):
            stage_05_self_contained(self.cfg, force=True)

        error_path = self.tmp / "05_self_contained" / "llm_error.json"
        self.assertTrue(error_path.exists())
        payload = json.loads(error_path.read_text(encoding="utf-8"))
        self.assertEqual(payload["stage"], "05_self_contained")
        self.assertIn("llm.enabled=true", payload["error"])

    def test_stage06_requires_llm_and_records_disabled_error(self) -> None:
        write_jsonl(
            self.tmp / "05_self_contained" / "self_contained.jsonl",
            [
                {
                    "instance_id": "s001_i0001",
                    "user_messages": ["请整理会议纪要"],
                    "cleaning": {"self_contain": {"self_contained": True, "brief_reason": "ok"}},
                }
            ],
        )

        with self.assertRaises(RuntimeError):
            stage_06_prompt_rewrite(self.cfg, force=True)

        error_path = self.tmp / "06_prompt_rewrite" / "llm_error.json"
        self.assertTrue(error_path.exists())
        payload = json.loads(error_path.read_text(encoding="utf-8"))
        self.assertEqual(payload["stage"], "06_prompt_rewrite")
        self.assertIn("llm.enabled=true", payload["error"])

    def test_stage06_records_llm_call_failure(self) -> None:
        write_jsonl(
            self.tmp / "05_self_contained" / "self_contained.jsonl",
            [
                {
                    "instance_id": "s001_i0001",
                    "user_messages": ["请整理会议纪要"],
                    "cleaning": {"self_contain": {"self_contained": True, "brief_reason": "ok"}},
                }
            ],
        )
        self.cfg["llm"]["enabled"] = True

        class BrokenPipeline:
            @staticmethod
            def self_contain_payload(row):
                return {"instance_id": row["instance_id"], "user_messages": row["user_messages"]}

            @staticmethod
            def rewrite_self_contain_prompt_one(*args, **kwargs):
                raise RuntimeError("synthetic rewrite failure")

        with patch.dict(os.environ, {"ECB_TEST_API_KEY": "test-key"}), patch(
            "enterprise_clawbench_construction.stages.stage_06_prompt_rewrite.cleaning_pipeline",
            return_value=BrokenPipeline,
        ):
            with self.assertRaises(RuntimeError):
                stage_06_prompt_rewrite(self.cfg, force=True)

        error_path = self.tmp / "06_prompt_rewrite" / "llm_error.json"
        self.assertTrue(error_path.exists())
        payload = json.loads(error_path.read_text(encoding="utf-8"))
        self.assertEqual(payload["stage"], "06_prompt_rewrite")
        self.assertIn("synthetic rewrite failure", payload["error"])
        failed_rows = (self.tmp / "06_prompt_rewrite" / "prompt_rewrite_failed.jsonl").read_text(encoding="utf-8")
        self.assertIn("s001_i0001", failed_rows)

    def test_stage07_requires_llm_and_records_disabled_error(self) -> None:
        write_jsonl(
            self.tmp / "06_prompt_rewrite" / "benchmark_prompts.jsonl",
            [{"instance_id": "s001_i0001", "benchmark_prompt": "请整理会议纪要"}],
        )

        with self.assertRaises(RuntimeError):
            stage_07_taxonomy(self.cfg, force=True)

        error_path = self.tmp / "07_taxonomy" / "llm_error.json"
        self.assertTrue(error_path.exists())
        payload = json.loads(error_path.read_text(encoding="utf-8"))
        self.assertEqual(payload["stage"], "07_taxonomy")
        self.assertIn("llm.enabled=true", payload["error"])


if __name__ == "__main__":
    unittest.main()
