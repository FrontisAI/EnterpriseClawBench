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

def stage_00_inventory(cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    root = run_dir(cfg)
    raw_dir = Path(str(cfg["input"].get("raw_session_dir") or "")).expanduser()
    session_ids = cfg["input"].get("session_ids") or None
    with StageRecorder(root, "00_inventory", cfg, force=force) as rec:
        out_path = rec.stage_dir / "session_inventory.jsonl"
        rows = [preflight_session(path) for path in session_dirs(raw_dir, session_ids=session_ids)]
        write_jsonl(out_path, rows)
        summary = {
            "raw_session_dir": str(raw_dir),
            "session_ids": session_ids or [],
            "raw_session_dir_exists": raw_dir.exists(),
            "session_dirs": len(rows),
            "protocol_ok": sum(1 for row in rows if row.get("protocol_ok")),
            "with_referenced_inputs": sum(1 for row in rows if row.get("referenced_input_paths")),
            "with_missing_referenced_inputs": sum(1 for row in rows if row.get("missing_referenced_inputs")),
            "raw_unicode_escape_lines": sum(int(row.get("raw_unicode_escape_lines") or 0) for row in rows),
        }
        write_json(rec.stage_dir / "summary.json", summary)
        rec.add_output(out_path)
        rec.add_output(rec.stage_dir / "summary.json")
        return rec.complete(summary)
