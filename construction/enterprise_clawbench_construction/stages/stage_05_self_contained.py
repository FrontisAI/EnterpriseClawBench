from __future__ import annotations

from typing import Any

from ..config import require_api_key, run_dir
from ..construction_core import cleaning_pipeline
from ..io_utils import copy_file, count_jsonl, write_json, write_jsonl
from ..manifest import StageRecorder
from .common import (
    clear_llm_error,
    mechanical_work_dir,
    record_llm_error,
    require_llm_enabled,
)


def _copy_self_contain_outputs(root, stage_dir) -> None:
    source_dir = mechanical_work_dir(root) / "08_self_contain"
    for name in (
        "self_contain.jsonl",
        "self_contain_decisions.jsonl",
        "self_contain_rejected.jsonl",
        "self_contain_failed.jsonl",
    ):
        path = source_dir / name
        if path.exists():
            target_name = "self_contained.jsonl" if name == "self_contain.jsonl" else name
            copy_file(path, stage_dir / target_name)


def stage_05_self_contained(cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    root = run_dir(cfg)
    llm = cfg["llm"]
    with StageRecorder(root, "05_self_contained", cfg, force=force) as rec:
        clear_llm_error(rec.stage_dir)
        for stale_name in (
            "self_contained.jsonl",
            "self_contain_decisions.jsonl",
            "self_contain_rejected.jsonl",
            "self_contain_failed.jsonl",
        ):
            stale_path = rec.stage_dir / stale_name
            if stale_path.exists():
                stale_path.unlink()
        src = root / "04_mechanical_join" / "mechanical_usable.jsonl"
        rec.add_input(src)
        if count_jsonl(src) == 0:
            for name in (
                "self_contained.jsonl",
                "self_contain_decisions.jsonl",
                "self_contain_rejected.jsonl",
                "self_contain_failed.jsonl",
            ):
                write_jsonl(rec.stage_dir / name, [])
            summary = {
                "input_this_run": 0,
                "decisions": 0,
                "kept": 0,
                "rejected": 0,
                "failed": 0,
                "model": str(llm["self_contain_model"]),
                "empty_input": True,
            }
            write_json(rec.stage_dir / "summary.json", summary)
            rec.add_output(rec.stage_dir / "self_contained.jsonl")
            rec.add_output(rec.stage_dir / "summary.json")
            return rec.complete(summary)
        require_llm_enabled(cfg, rec.stage_dir, "05_self_contained")
        try:
            api_key = require_api_key(cfg)
        except Exception as exc:
            record_llm_error(rec.stage_dir, "05_self_contained", exc, context={"phase": "api_key"})
            raise
        pipeline = cleaning_pipeline()
        try:
            summary = pipeline.stage_self_contain(
                mechanical_work_dir(root),
                api_key=api_key,
                base_url=str(llm["base_url"]),
                model=str(llm["self_contain_model"]),
                workers=int(llm["workers"]),
                max_attempts=int(llm["max_attempts"]),
                timeout=float(llm["timeout"]),
                limit=llm.get("limit"),
                resume=False,
                progress_every=int(cfg["mechanical"].get("progress_every") or 100),
                rewrite_prompt=False,
            )
        except Exception as exc:
            _copy_self_contain_outputs(root, rec.stage_dir)
            record_llm_error(rec.stage_dir, "05_self_contained", exc, context={"phase": "self_contain"})
            raise
        _copy_self_contain_outputs(root, rec.stage_dir)
        write_json(rec.stage_dir / "summary.json", summary)
        rec.add_output(rec.stage_dir / "self_contained.jsonl")
        rec.add_output(rec.stage_dir / "summary.json")
        if int(summary.get("failed") or 0) > 0:
            exc = RuntimeError(f"05_self_contained had {summary['failed']} failed LLM calls")
            record_llm_error(rec.stage_dir, "05_self_contained", exc, context={"summary": summary})
            raise exc
        return rec.complete(summary)
