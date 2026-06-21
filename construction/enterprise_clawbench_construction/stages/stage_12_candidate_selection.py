from __future__ import annotations

from typing import Any

from ..config import run_dir
from ..io_utils import count_jsonl, read_jsonl, write_json, write_jsonl
from ..manifest import StageRecorder


def stage_12_candidate_selection(cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    root = run_dir(cfg)
    src = root / "11_semantic_rubric" / "eval_tasks.ready.jsonl"
    with StageRecorder(root, "12_candidate_selection", cfg, force=force) as rec:
        rec.add_input(src)
        rows = read_jsonl(src)
        max_tasks = cfg["selection"].get("max_tasks")
        if max_tasks is not None:
            rows = rows[: int(max_tasks)]
        out_path = rec.stage_dir / "selected_tasks.jsonl"
        write_jsonl(out_path, rows)
        summary = {"input": count_jsonl(src), "selected": len(rows), "max_tasks": max_tasks}
        write_json(rec.stage_dir / "summary.json", summary)
        rec.add_output(out_path)
        return rec.complete(summary)
