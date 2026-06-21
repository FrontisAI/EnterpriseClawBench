from __future__ import annotations

import concurrent.futures
from typing import Any

from ..config import require_api_key, run_dir
from ..construction_core import cleaning_pipeline
from ..io_utils import count_jsonl, read_jsonl, write_json, write_jsonl
from ..manifest import StageRecorder, now_iso
from .common import (
    clear_llm_error,
    fixture_paths_for,
    record_llm_error,
    require_llm_enabled,
    source_session_id,
    task_id_for,
)


def _rewrite_one(row: dict[str, Any], cfg: dict[str, Any], api_key: str) -> dict[str, Any]:
    llm = cfg["llm"]
    pipeline = cleaning_pipeline()
    decision = dict(((row.get("cleaning") or {}).get("self_contain") or {}))
    if not decision.get("self_contained"):
        raise RuntimeError(f"row is not marked self_contained: {row.get('instance_id')}")
    payload = pipeline.self_contain_payload(row)
    result = pipeline.rewrite_self_contain_prompt_one(
        payload,
        decision,
        api_key=api_key,
        base_url=str(llm["base_url"]),
        model=str(llm.get("prompt_rewrite_model") or llm["self_contain_model"]),
        max_attempts=int(llm["max_attempts"]),
        timeout=float(llm["timeout"]),
    )
    benchmark_prompt = str(result["rewritten_prompt"]).strip()
    cleaning = dict(row.get("cleaning") or {})
    self_contain = dict(cleaning.get("self_contain") or {})
    self_contain["rewritten_prompt"] = benchmark_prompt
    self_contain["prompt_rewrite_attempts"] = result.get("attempts")
    self_contain["prompt_rewritten_at"] = now_iso()
    cleaning["self_contain"] = self_contain
    return {
        **row,
        "cleaning": cleaning,
        "task_id": task_id_for(row),
        "source_session_id": source_session_id(row),
        "benchmark_prompt": benchmark_prompt,
        "input_fixture_paths": fixture_paths_for(row),
        "urls": pipeline.extract_instance_urls(row),
    }


def stage_06_prompt_rewrite(cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    root = run_dir(cfg)
    src = root / "05_self_contained" / "self_contained.jsonl"
    with StageRecorder(root, "06_prompt_rewrite", cfg, force=force) as rec:
        clear_llm_error(rec.stage_dir)
        rec.add_input(src)
        require_llm_enabled(cfg, rec.stage_dir, "06_prompt_rewrite")
        try:
            api_key = require_api_key(cfg)
        except Exception as exc:
            record_llm_error(rec.stage_dir, "06_prompt_rewrite", exc, context={"phase": "api_key"})
            raise
        input_rows = read_jsonl(src)
        rows: list[dict[str, Any]] = []
        failures: list[dict[str, Any]] = []
        workers = max(1, int(cfg["llm"].get("workers") or 1))
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
            future_to_row = {executor.submit(_rewrite_one, row, cfg, api_key): row for row in input_rows}
            for future in concurrent.futures.as_completed(future_to_row):
                row = future_to_row[future]
                try:
                    rows.append(future.result())
                except Exception as exc:
                    failures.append(
                        {
                            "instance_id": row.get("instance_id"),
                            "task_id": task_id_for(row),
                            "error": f"{type(exc).__name__}: {exc}",
                            "failed_at": now_iso(),
                            "phase": "prompt_rewrite",
                        }
                    )
        selected_order = {str(row.get("instance_id")): idx for idx, row in enumerate(input_rows)}
        rows.sort(key=lambda row: selected_order.get(str(row.get("instance_id")), 10**9))
        out_path = rec.stage_dir / "benchmark_prompts.jsonl"
        write_jsonl(out_path, rows)
        failed_path = rec.stage_dir / "prompt_rewrite_failed.jsonl"
        if failures:
            write_jsonl(failed_path, failures)
        elif failed_path.exists():
            failed_path.unlink()
        summary = {"input": count_jsonl(src), "output": len(rows), "failed": len(failures)}
        write_json(rec.stage_dir / "summary.json", summary)
        rec.add_output(out_path)
        rec.add_output(rec.stage_dir / "summary.json")
        if failures:
            exc = RuntimeError(f"06_prompt_rewrite had {len(failures)} failed LLM calls; first_error={failures[0]['error']}")
            record_llm_error(rec.stage_dir, "06_prompt_rewrite", exc, context={"summary": summary, "failed_path": str(failed_path)})
            raise exc
        return rec.complete(summary)
