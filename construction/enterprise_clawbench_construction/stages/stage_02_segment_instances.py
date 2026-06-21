from __future__ import annotations

from typing import Any

import os

from ..config import require_api_key, run_dir
from ..construction_core import pipeline_script
from ..io_utils import read_jsonl, write_json, write_jsonl
from ..llm_client import OpenAICompatibleChatClient
from ..manifest import StageRecorder
from .common import normalize_segmented_instance

def stage_02_segment_instances(cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    root = run_dir(cfg)
    turns_path = root / "01_extract_turns" / "turn_units.jsonl"
    with StageRecorder(root, "02_segment_instances", cfg, force=force) as rec:
        rec.add_input(turns_path)
        segmenter = pipeline_script("02_segment_instances.py")
        seg_cfg = cfg.get("segmentation", {})
        use_llm = bool(seg_cfg.get("use_llm", False))
        llm_client = None
        if use_llm:
            if not cfg.get("llm", {}).get("enabled", True):
                error = {
                    "stage": "02_segment_instances",
                    "error": "segmentation.use_llm=true requires llm.enabled=true",
                }
                write_json(rec.stage_dir / "llm_error.json", error)
                raise RuntimeError(error["error"])
            api_key = require_api_key(cfg)
            llm_client = OpenAICompatibleChatClient(
                api_key=api_key,
                base_url=str(cfg.get("llm", {}).get("base_url") or "https://www.dmxapi.cn/v1"),
                timeout=float(cfg.get("llm", {}).get("timeout") or 120.0),
            )
            model = str(seg_cfg.get("model") or cfg.get("llm", {}).get("segmentation_model") or "claude-haiku-4-5")
            os.environ["FRONTIS_BOUNDARY_MODEL"] = model
        turns = read_jsonl(turns_path)
        turns_by_id = {str(turn.get("turn_id")): turn for turn in turns}
        by_trace: dict[str, list[dict[str, Any]]] = {}
        for turn in turns:
            by_trace.setdefault(str(turn.get("trace_id")), []).append(turn)
        all_raw_instances: list[dict[str, Any]] = []
        all_boundaries: list[dict[str, Any]] = []
        for trace_id, trace_turns in by_trace.items():
            trace_turns.sort(key=lambda item: int(item.get("turn_idx") or 0))
            if not trace_turns:
                continue
            instances, boundaries = segmenter.segment_one_trace(trace_turns, llm_client=llm_client)
            all_raw_instances.extend(instances)
            all_boundaries.extend(boundaries)
        raw_instances_path = rec.stage_dir / "segmented_instances.raw.jsonl"
        task_instances_path = rec.stage_dir / "task_instances.jsonl"
        boundaries_path = rec.stage_dir / "boundaries.jsonl"
        write_jsonl(raw_instances_path, all_raw_instances)
        write_jsonl(boundaries_path, all_boundaries)
        normalized = [normalize_segmented_instance(item, turns_by_id) for item in all_raw_instances]
        write_jsonl(task_instances_path, normalized)
        summary = {
            "turns": len(turns),
            "traces": len(by_trace),
            "segmented_instances": len(all_raw_instances),
            "boundaries": len(all_boundaries),
            "use_llm": use_llm,
            "llm_boundaries": sum(1 for item in all_boundaries if item.get("used_llm")),
            "ambig_default_split": sum(1 for item in all_boundaries if item.get("reason") == "ambig-default-split"),
        }
        write_json(rec.stage_dir / "summary.json", summary)
        rec.add_output(raw_instances_path)
        rec.add_output(task_instances_path)
        rec.add_output(boundaries_path)
        return rec.complete(summary)
