from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from .runner import run_tasks


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="enterprise-clawbench-sandbox")
    sub = parser.add_subparsers(dest="cmd", required=True)

    run = sub.add_parser("run", help="Run eval-task JSONL rows in open-sandbox.")
    run.add_argument("--tasks", required=True, help="eval_tasks JSONL produced by construction stage 15.")
    run.add_argument("--out-dir", default=None, help="Output run directory consumed by enterprise-clawbench-eval. If omitted, a timestamped directory is created under evaluation_runs/.")
    run.add_argument("--agent", default="deepagents")
    run.add_argument("--model", default="claude-sonnet-4-6")
    run.add_argument("--workers", type=int, default=4)
    run.add_argument("--base-url", default=None, help="Open-sandbox base URL. Omit to use SDK default.")
    run.add_argument("--sandbox-api-key-env", default=None)
    run.add_argument("--timeout", type=float, default=3600.0)
    run.add_argument("--chat-timeout", type=float, default=1800.0)
    run.add_argument("--download-max-depth", type=int, default=6)
    run.add_argument("--memory", default=None)
    run.add_argument("--cpu", default=None)
    run.add_argument("--limit", type=int, default=None)
    run.add_argument("--skip-existing", action=argparse.BooleanOptionalAction, default=True)
    run.add_argument("--clean-failed", action=argparse.BooleanOptionalAction, default=True)
    run.add_argument("--download-history", action=argparse.BooleanOptionalAction, default=True)
    run.add_argument("--kill-sandbox", action=argparse.BooleanOptionalAction, default=True)
    run.add_argument("--append-results", action=argparse.BooleanOptionalAction, default=False)
    run.add_argument("--dry-run", action="store_true")
    run.set_defaults(func=cmd_run)
    return parser


def cmd_run(args: argparse.Namespace) -> int:
    if not args.out_dir:
        stamp = time.strftime("%Y%m%d_%H%M%S")
        agent = str(args.agent).replace("/", "_")
        model = str(args.model).replace("/", "_")
        args.out_dir = str(Path("evaluation_runs") / f"sandbox_{agent}_{model}_{stamp}")
    summary = run_tasks(args)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary.get("status") in {"completed", "dry_run"} else 1


def main() -> int:
    args = build_parser().parse_args()
    return int(args.func(args) or 0)


if __name__ == "__main__":
    raise SystemExit(main())
