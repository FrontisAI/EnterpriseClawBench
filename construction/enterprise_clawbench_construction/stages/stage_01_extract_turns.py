from __future__ import annotations

import argparse
import os
import shutil
from collections import Counter
from pathlib import Path
from typing import Any

from ..config import require_api_key, run_dir
from ..io_utils import clean_dir, copy_file, count_jsonl, read_json, read_jsonl, safe_name, write_json, write_jsonl
from ..construction_core import cleaning_pipeline, eval_task_enrichment, kept_task_pack, pipeline_script
from ..manifest import StageRecorder, now_iso
from ..session_protocol import preflight_session, session_dirs, trace_from_session_dir
from .common import (
    fixture_paths_for,
    infer_output_type,
    mechanical_work_dir,
    prompt_from_row,
    resolved_fixture_files,
    rubric_payload,
    source_session_id,
    task_id_for,
    normalize_segmented_instance,
)

def stage_01_extract_turns(cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    root = run_dir(cfg)
    raw_dir = Path(str(cfg["input"].get("raw_session_dir") or "")).expanduser()
    session_ids = cfg["input"].get("session_ids") or None
    with StageRecorder(root, "01_extract_turns", cfg, force=force) as rec:
        turns_path = rec.stage_dir / "turn_units.jsonl"
        steps_path = rec.stage_dir / "tool_steps.jsonl"
        trace_manifest_path = rec.stage_dir / "trace_manifest.jsonl"
        extractor = pipeline_script("01_extract_turns.py")
        turns: list[dict[str, Any]] = []
        steps: list[dict[str, Any]] = []
        trace_manifest: list[dict[str, Any]] = []
        rec.add_input(raw_dir)
        max_sessions = cfg.get("turn_extraction", {}).get("max_sessions")
        mode = "raw_session_history"
        for session_dir in session_dirs(raw_dir, max_sessions=max_sessions, session_ids=session_ids):
            trace = trace_from_session_dir(session_dir)
            if trace is None:
                trace_manifest.append({"session_id": session_dir.name, "status": "no_messages", "path": str(session_dir)})
                continue
            try:
                trace_turns = extractor.split_into_turns(trace)
                trace_steps = extractor.steps_for_jsonl(trace, trace_turns)
                turns.extend(trace_turns)
                steps.extend(trace_steps)
                trace_manifest.append({"session_id": session_dir.name, "status": "ok", "turns": len(trace_turns), "steps": len(trace_steps), "path": str(session_dir)})
            except Exception as exc:
                trace_manifest.append({"session_id": session_dir.name, "status": "failed", "error": f"{type(exc).__name__}: {exc}", "path": str(session_dir)})
        write_jsonl(turns_path, turns)
        write_jsonl(steps_path, steps)
        write_jsonl(trace_manifest_path, trace_manifest)
        summary = {
            "mode": mode,
            "raw_session_dir": str(raw_dir),
            "session_ids": session_ids or [],
            "turns": len(turns),
            "steps": len(steps),
            "traces_ok": sum(1 for item in trace_manifest if item.get("status") == "ok"),
            "traces_failed": sum(1 for item in trace_manifest if item.get("status") == "failed"),
        }
        write_json(rec.stage_dir / "summary.json", summary)
        rec.add_output(turns_path)
        rec.add_output(steps_path)
        rec.add_output(trace_manifest_path)
        rec.add_output(rec.stage_dir / "summary.json")
        return rec.complete(summary)
