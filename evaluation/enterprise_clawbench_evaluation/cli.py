from __future__ import annotations

import argparse
import json
from pathlib import Path

from .judge import judge_case
from .io_utils import read_json, write_json, write_jsonl
from .report import write_summary
from .run_protocol import iter_case_dirs, load_tasks, task_for_case, validate_run


def main() -> int:
    parser = argparse.ArgumentParser(prog="enterprise-clawbench-eval")
    sub = parser.add_subparsers(dest="cmd", required=True)

    validate = sub.add_parser("validate-run", help="Validate an external run directory.")
    validate.add_argument("--tasks", required=True, help="eval_tasks.jsonl from construction pipeline")
    validate.add_argument("--run-dir", required=True, help="directory containing one subdirectory per task_id")
    validate.set_defaults(func=cmd_validate_run)

    judge = sub.add_parser("judge-run", help="Run rule checks and LLM judges on an external run directory.")
    judge.add_argument("--tasks", required=True)
    judge.add_argument("--run-dir", required=True)
    judge.add_argument("--out-dir", required=True)
    judge.add_argument("--base-url", default="https://www.dmxapi.cn/v1")
    judge.add_argument("--api-key-env", default="DMX_API_KEY")
    judge.add_argument("--text-judge-model", default="claude-sonnet-4-6")
    judge.add_argument("--visual-judge-model", default="claude-sonnet-4-6")
    judge.add_argument("--text-judge-name", default="semantic_sonnet_text_judge")
    judge.add_argument("--visual-judge-name", default="semantic_sonnet_visual_judge")
    judge.add_argument("--max-output-files", type=int, default=1000)
    judge.add_argument("--max-output-images", type=int, default=32)
    judge.add_argument("--max-output-pages", type=int, default=6)
    judge.add_argument("--max-output-text-chars", type=int, default=12000)
    judge.add_argument("--max-tokens", type=int, default=1536)
    judge.add_argument("--timeout", type=float, default=240.0)
    judge.add_argument("--playwright-browsers-path", default=None)
    judge.add_argument("--no-text-judge", action="store_true", help="skip audit text judge")
    judge.add_argument("--force", action="store_true", help="rerun judge even if a case already has enterprise_clawbench_judge_result.json")
    judge.set_defaults(func=cmd_judge_run)

    args = parser.parse_args()
    return int(args.func(args) or 0)


def cmd_validate_run(args: argparse.Namespace) -> int:
    tasks = load_tasks(Path(args.tasks))
    issues = validate_run(Path(args.run_dir), tasks)
    print(json.dumps({"issue_count": len(issues), "issues": issues}, ensure_ascii=False, indent=2))
    return 1 if issues else 0


def cmd_judge_run(args: argparse.Namespace) -> int:
    tasks = load_tasks(Path(args.tasks))
    run_dir = Path(args.run_dir)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    args.run_text_judge = not args.no_text_judge

    rows = []
    skipped = []
    for case_dir in iter_case_dirs(run_dir):
        task = task_for_case(case_dir, tasks)
        if task is None:
            skipped.append({"case_dir": str(case_dir), "reason": "task_not_found"})
            continue
        existing = case_dir / "enterprise_clawbench_judge_result.json"
        if existing.exists() and not args.force:
            result = read_json(existing)
            result["judge_status"] = "skipped_existing"
        else:
            result = judge_case(task, case_dir, args)
            result["judge_status"] = "completed"
        rows.append(result)

    write_jsonl(out_dir / "judge_results.jsonl", rows)
    write_json(out_dir / "judge_skipped.json", {"skipped": skipped})
    write_summary(out_dir, rows)
    print(json.dumps({"judged": len(rows), "skipped": len(skipped), "out_dir": str(out_dir)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
