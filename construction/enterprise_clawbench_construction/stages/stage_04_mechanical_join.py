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

def stage_04_mechanical_join(cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    root = run_dir(cfg)
    work_dir = mechanical_work_dir(root)
    with StageRecorder(root, "04_mechanical_join", cfg, force=force) as rec:
        pipeline = cleaning_pipeline()
        summary = pipeline.stage_mechanical_join(work_dir)
        usable_src = work_dir / "07_mechanical_join" / "mechanical_usable.jsonl"
        rejected_src = work_dir / "07_mechanical_join" / "mechanical_rejected.jsonl"
        usable_dst = rec.stage_dir / "mechanical_usable.jsonl"
        rejected_dst = rec.stage_dir / "mechanical_rejected.jsonl"
        copy_file(usable_src, usable_dst)
        copy_file(rejected_src, rejected_dst)
        write_json(rec.stage_dir / "summary.json", summary)
        rec.add_input(usable_src)
        rec.add_output(usable_dst)
        rec.add_output(rejected_dst)
        return rec.complete(summary)
