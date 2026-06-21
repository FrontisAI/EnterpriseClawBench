from __future__ import annotations

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from enterprise_clawbench_evaluation.artifacts import artifact_files, route_for_artifacts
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


if __name__ == "__main__":
    unittest.main()
