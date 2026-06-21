from __future__ import annotations

import argparse
import json
from pathlib import Path

from .config import load_config, run_dir
from .stages import STAGE_ORDER, run_all, run_stage


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="EnterpriseClawBench file-driven construction pipeline")
    sub = parser.add_subparsers(dest="cmd", required=True)

    run = sub.add_parser("run", help="Run construction stages in order")
    run.add_argument("--config", required=True)
    run.add_argument("--force", action="store_true", help="Rerun stages and overwrite stage manifests")
    run.add_argument("--from-stage", choices=STAGE_ORDER)
    run.add_argument("--to-stage", choices=STAGE_ORDER)

    stage = sub.add_parser("stage", help="Run one stage")
    stage.add_argument("stage", choices=STAGE_ORDER)
    stage.add_argument("--config", required=True)
    stage.add_argument("--force", action="store_true")

    sub.add_parser("list-stages", help="Print stage order")

    validate = sub.add_parser("validate-pack", help="Validate an existing pack through the configured run metadata")
    validate.add_argument("--config", required=True)
    validate.add_argument("--force", action="store_true")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.cmd == "list-stages":
        print("\n".join(STAGE_ORDER))
        return 0
    cfg = load_config(Path(args.config))
    if args.cmd == "run":
        results = run_all(cfg, force=args.force, from_stage=args.from_stage, to_stage=args.to_stage)
        print(json.dumps({"run_dir": str(run_dir(cfg)), "stages": results}, ensure_ascii=False, indent=2))
        return 0
    if args.cmd == "stage":
        result = run_stage(args.stage, cfg, force=args.force)
        print(json.dumps({"run_dir": str(run_dir(cfg)), "result": result}, ensure_ascii=False, indent=2))
        return 0
    if args.cmd == "validate-pack":
        result = run_stage("14_pack_validate", cfg, force=args.force)
        print(json.dumps({"run_dir": str(run_dir(cfg)), "result": result}, ensure_ascii=False, indent=2))
        return 0
    raise AssertionError(args.cmd)


if __name__ == "__main__":
    raise SystemExit(main())
