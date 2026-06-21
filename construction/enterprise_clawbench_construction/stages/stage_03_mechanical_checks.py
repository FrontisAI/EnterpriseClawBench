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

def stage_03_mechanical_checks(cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    root = run_dir(cfg)
    instances = root / "02_segment_instances" / "task_instances.jsonl"
    raw_root = Path(str(cfg["input"].get("raw_session_dir") or "")).expanduser()
    mech = cfg["mechanical"]
    work_dir = mechanical_work_dir(root)
    with StageRecorder(root, "03_mechanical_checks", cfg, force=force) as rec:
        if force and work_dir.exists():
            shutil.rmtree(work_dir)
        work_dir.mkdir(parents=True, exist_ok=True)
        rec.add_input(instances)
        pipeline = cleaning_pipeline()
        summaries: dict[str, Any] = {}
        summaries["length"] = pipeline.stage_length(instances, work_dir, min_user_chars=int(mech["min_user_chars"]), progress_every=int(mech["progress_every"]))
        summaries["fixture"] = pipeline.stage_fixture(instances, work_dir, raw_root, progress_every=int(mech["progress_every"]))
        summaries["redaction"] = pipeline.stage_redaction(instances, work_dir, raw_root, progress_every=int(mech["progress_every"]))
        summaries["network"] = pipeline.stage_network(
            pipeline.high_confidence_redaction_path(work_dir),
            work_dir,
            workers=int(mech["network_workers"]),
            attempts=int(mech["network_attempts"]),
            timeout=float(mech["network_timeout"]),
            progress_every=int(mech["progress_every"]),
        )
        summaries["length_rescue"] = pipeline.stage_length_rescue(work_dir)
        summaries["fixture_rescue"] = pipeline.stage_fixture_rescue(work_dir, raw_root)
        report_path = rec.stage_dir / "mechanical_gate_report.json"
        write_json(report_path, {"created_at": now_iso(), "mechanical_work_dir": str(work_dir), "summaries": summaries})
        rec.add_output(report_path)
        return rec.complete({"mechanical_work_dir": str(work_dir), "summaries": summaries})
