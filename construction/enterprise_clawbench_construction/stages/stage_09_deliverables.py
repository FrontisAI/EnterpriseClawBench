from __future__ import annotations

from collections import Counter
from typing import Any

from ..config import run_dir
from ..io_utils import count_jsonl, read_jsonl, write_json, write_jsonl
from ..manifest import StageRecorder
from .common import infer_output_type


def stage_09_deliverables(cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    root = run_dir(cfg)
    src = root / "08_skill_subclass" / "subclass_assigned.jsonl"
    with StageRecorder(root, "09_deliverables", cfg, force=force) as rec:
        rec.add_input(src)
        rows = []
        dist = Counter()
        for row in read_jsonl(src):
            output_type = infer_output_type(row)
            dist[output_type] += 1
            expected_outputs = [] if output_type == "none" else [
                {"type": output_type, "required": True, "min_count": 1, "max_count": 3, "exact_filename_required": False}
            ]
            rows.append({**row, "expected_output_type": output_type, "expected_outputs": expected_outputs})
        out_path = rec.stage_dir / "deliverables.jsonl"
        write_jsonl(out_path, rows)
        summary = {"input": count_jsonl(src), "output": len(rows), "output_type_dist": dict(dist.most_common())}
        write_json(rec.stage_dir / "summary.json", summary)
        rec.add_output(out_path)
        return rec.complete(summary)
