from __future__ import annotations

import json
import unittest
from argparse import Namespace
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from enterprise_clawbench_evaluation.artifacts import artifact_files, route_for_artifacts
from enterprise_clawbench_evaluation.cli import cmd_judge_run
from enterprise_clawbench_evaluation.judge import _parse_answer, judge_case
from enterprise_clawbench_evaluation.report import choose_main_score
from enterprise_clawbench_evaluation.run_protocol import validate_case_dir


class EvaluationContractTests(unittest.TestCase):
    def test_visual_case_without_visual_judge_does_not_fallback_to_text(self) -> None:
        result = choose_main_score(
            visual_required=True,
            text_judge={"semantic_score": 0.8, "formal_score": 0.8},
            visual_judge=None,
        )

        self.assertIsNone(result["main_score"])
        self.assertEqual(result["main_score_route"], "visual")
        self.assertEqual(result["main_score_error"], "visual_judge_missing")

    def test_artifact_filter_keeps_real_outputs_and_drops_runtime_noise(self) -> None:
        with TemporaryDirectory() as tmp:
            artifacts = Path(tmp) / "artifacts"
            artifacts.mkdir()
            (artifacts / "report.md").write_text("# report", encoding="utf-8")
            (artifacts / "page.html").write_text("<html></html>", encoding="utf-8")
            (artifacts / "crop_tmp.png").write_bytes(b"not-relevant")
            (artifacts / "debug_tsv.tsv").write_text("debug", encoding="utf-8")
            (artifacts / "__pycache__").mkdir()
            (artifacts / "__pycache__" / "x.pyc").write_bytes(b"x")

            files = [p.name for p in artifact_files(artifacts)]

            self.assertEqual(files, ["page.html", "report.md"])
            self.assertEqual(route_for_artifacts([artifacts / "report.md"]), "text")
            self.assertEqual(route_for_artifacts([artifacts / "page.html", artifacts / "report.md"]), "visual")

    def test_case_protocol_requires_response_and_artifact_dir(self) -> None:
        with TemporaryDirectory() as tmp:
            case_dir = Path(tmp) / "task-1"
            case_dir.mkdir()

            issues = validate_case_dir(case_dir)
            self.assertEqual({issue["reason"] for issue in issues}, {"missing_response_txt", "missing_artifacts_dir"})

            (case_dir / "response.txt").write_text("done", encoding="utf-8")
            (case_dir / "artifacts").mkdir()
            self.assertEqual(validate_case_dir(case_dir), [])

    def test_visual_case_runs_visual_judge_only(self) -> None:
        with TemporaryDirectory() as tmp:
            case_dir = Path(tmp) / "task-visual"
            artifacts = case_dir / "artifacts"
            artifacts.mkdir(parents=True)
            (case_dir / "response.txt").write_text("done", encoding="utf-8")
            (artifacts / "page.html").write_text("<html><body>ok</body></html>", encoding="utf-8")
            args = Namespace(
                max_output_files=100,
                run_text_judge=True,
                playwright_browsers_path=None,
            )

            with patch("enterprise_clawbench_evaluation.judge._run_text_judge") as text_judge, \
                 patch("enterprise_clawbench_evaluation.judge._run_visual_judge") as visual_judge:
                visual_judge.return_value = {
                    "semantic_score": 0.7,
                    "formal_score": 0.7,
                    "parse_error": None,
                }

                result = judge_case({"task_id": "task-visual"}, case_dir, args)

            text_judge.assert_not_called()
            visual_judge.assert_called_once()
            self.assertIsNone(result["text_judge"])
            self.assertEqual(result["main_score_route"], "visual")
            self.assertEqual(result["main_score"], 0.7)

    def test_parse_answer_recovers_scores_from_invalid_comment_json(self) -> None:
        raw = """
{
  "scores": {
    "grounded_accuracy": 0.82,
    "task_relevance": 0.90,
    "substantive_depth": 0.88,
    "practical_utility": 0.90,
    "communication_quality": 0.92
  },
  "comments": {
    "grounded_accuracy": "包含未转义的"背景网格"说明",
    "task_relevance": "任务相关",
    "substantive_depth": "有深度",
    "practical_utility": "有用",
    "communication_quality": "清晰"
  },
  "comment": "ok"
}
"""

        parsed, error = _parse_answer(raw)

        self.assertIsNone(error)
        self.assertEqual(parsed["parse_recovery_method"], "local_json_repair")
        self.assertEqual(parsed["scores"]["grounded_accuracy"], 0.82)
        self.assertEqual(parsed["scores"]["communication_quality"], 0.92)
        self.assertEqual(parsed["comments"]["grounded_accuracy"], '包含未转义的"背景网格"说明')
        self.assertEqual(parsed["comments"]["communication_quality"], "清晰")
        self.assertEqual(parsed["comment"], "ok")

    def test_judge_run_skips_existing_case_without_force(self) -> None:
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            tasks = root / "tasks.jsonl"
            tasks.write_text('{"task_id":"task-1"}\n', encoding="utf-8")
            case_dir = root / "run" / "task-1"
            (case_dir / "artifacts").mkdir(parents=True)
            (case_dir / "response.txt").write_text("done", encoding="utf-8")
            (case_dir / "enterprise_clawbench_judge_result.json").write_text(
                json.dumps({"task_id": "task-1", "main_score": 0.5}),
                encoding="utf-8",
            )
            args = Namespace(
                tasks=str(tasks),
                run_dir=str(root / "run"),
                out_dir=str(root / "judged"),
                no_text_judge=False,
                force=False,
            )

            with patch("enterprise_clawbench_evaluation.cli.judge_case") as judge_case_mock:
                rc = cmd_judge_run(args)

            self.assertEqual(rc, 0)
            judge_case_mock.assert_not_called()
            judged = (root / "judged" / "judge_results.jsonl").read_text(encoding="utf-8")
            self.assertIn("skipped_existing", judged)


if __name__ == "__main__":
    unittest.main()
