from __future__ import annotations

import concurrent.futures
from collections import Counter
from typing import Any

from ..config import require_api_key, run_dir
from ..construction_core import cleaning_pipeline
from ..io_utils import read_jsonl, write_json, write_jsonl
from ..manifest import StageRecorder, now_iso
from .common import (
    clear_llm_error,
    task_id_for,
    record_llm_error,
    require_llm_enabled,
)


def _classify_one(row: dict[str, Any], cfg: dict[str, Any], api_key: str) -> dict[str, Any]:
    llm = cfg["llm"]
    pipeline = cleaning_pipeline()
    return pipeline.classify_big_class_one(
        row,
        api_key=api_key,
        base_url=str(llm["base_url"]),
        model=str(llm["big_class_model"]),
        max_attempts=int(llm["max_attempts"]),
        timeout=float(llm["timeout"]),
    )


def stage_07_taxonomy(cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    root = run_dir(cfg)
    src = root / "06_prompt_rewrite" / "benchmark_prompts.jsonl"
    with StageRecorder(root, "07_taxonomy", cfg, force=force) as rec:
        clear_llm_error(rec.stage_dir)
        rec.add_input(src)
        require_llm_enabled(cfg, rec.stage_dir, "07_taxonomy")
        try:
            api_key = require_api_key(cfg)
        except Exception as exc:
            record_llm_error(rec.stage_dir, "07_taxonomy", exc, context={"phase": "api_key"})
            raise
        rows = read_jsonl(src)
        assignments: dict[str, dict[str, Any]] = {}
        failures: list[dict[str, Any]] = []
        workers = max(1, int(cfg["llm"].get("workers") or 1))
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
            future_to_row = {executor.submit(_classify_one, row, cfg, api_key): row for row in rows}
            for future in concurrent.futures.as_completed(future_to_row):
                row = future_to_row[future]
                try:
                    result = future.result()
                    assignments[str(row.get("instance_id"))] = result
                except Exception as exc:
                    failures.append(
                        {
                            "instance_id": row.get("instance_id"),
                            "task_id": task_id_for(row),
                            "error": f"{type(exc).__name__}: {exc}",
                            "failed_at": now_iso(),
                            "phase": "big_class",
                        }
                    )
        out_rows = []
        dist = Counter()
        for row in rows:
            iid = str(row.get("instance_id"))
            assignment = assignments.get(iid, {})
            if not assignment:
                continue
            big_class = assignment.get("big_class")
            out = {
                **row,
                "big_class": big_class,
                "role_class": big_class,
                "role_definition": assignment.get("role_definition"),
                "taxonomy_assignment": assignment,
            }
            dist[str(big_class)] += 1
            out_rows.append(out)
        out_path = rec.stage_dir / "taxonomy_assigned.jsonl"
        write_jsonl(out_path, out_rows)
        failed_path = rec.stage_dir / "taxonomy_failed.jsonl"
        if failures:
            write_jsonl(failed_path, failures)
        elif failed_path.exists():
            failed_path.unlink()
        summary = {"input": len(rows), "output": len(out_rows), "failed": len(failures), "big_class_dist": dict(dist.most_common())}
        write_json(rec.stage_dir / "summary.json", summary)
        rec.add_output(out_path)
        rec.add_output(rec.stage_dir / "summary.json")
        if failures:
            exc = RuntimeError(f"07_taxonomy had {len(failures)} failed LLM calls; first_error={failures[0]['error']}")
            record_llm_error(rec.stage_dir, "07_taxonomy", exc, context={"summary": summary, "failed_path": str(failed_path)})
            raise exc
        return rec.complete(summary)
