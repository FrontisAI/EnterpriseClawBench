from __future__ import annotations

from typing import Any

from ..config import run_dir
from ..construction_core import kept_task_pack
from ..io_utils import write_json
from ..manifest import StageRecorder


def stage_15_export(cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    root = run_dir(cfg)
    pack_dir = root / "13_pack_writer" / str(cfg["pack"].get("name") or "task_pack")
    out_path = root / "15_export" / "eval_tasks.from_task_pack.jsonl"
    with StageRecorder(root, "15_export", cfg, force=force) as rec:
        rec.add_input(root / "13_pack_writer" / "summary.json")
        summary = kept_task_pack().write_task_pack_jsonl(pack_dir, out_path)
        write_json(rec.stage_dir / "summary.json", summary)
        rec.add_output(out_path)
        return rec.complete(summary)
