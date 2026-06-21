from __future__ import annotations

from pathlib import Path
from typing import Any

from ..config import run_dir
from ..io_utils import clean_dir, copy_file, read_jsonl, safe_name, write_json
from ..manifest import StageRecorder, now_iso
from .common import prompt_from_row, resolved_fixture_files, rubric_payload, source_session_id, task_id_for


def stage_13_pack_writer(cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    root = run_dir(cfg)
    src = root / "12_candidate_selection" / "selected_tasks.jsonl"
    with StageRecorder(root, "13_pack_writer", cfg, force=force) as rec:
        rec.add_input(src)
        pack_dir = rec.stage_dir / str(cfg["pack"].get("name") or "task_pack")
        if force:
            clean_dir(pack_dir)
        else:
            pack_dir.mkdir(parents=True, exist_ok=True)
        rows = read_jsonl(src)
        fixture_missing = 0
        for order, row in enumerate(rows, 1):
            task_id = task_id_for(row)
            task_dir = pack_dir / f"{order:04d}_{safe_name(task_id)}"
            clean_dir(task_dir)
            prompt = prompt_from_row(row)
            (task_dir / "prompt.md").write_text(f"# {task_id}\n\n{prompt.strip()}\n", encoding="utf-8")
            fixtures_dir = task_dir / "fixtures"
            fixture_manifest = []
            for fx in resolved_fixture_files(row, cfg):
                src_path = Path(str(fx["source_path"]))
                rel = Path(str(fx.get("target_path") or f"inputs/{src_path.name}")).name
                dst = fixtures_dir / rel
                if src_path.exists():
                    copy_file(src_path, dst)
                    fixture_manifest.append({**fx, "pack_relative_path": str(dst.relative_to(task_dir)), "status": "copied"})
                else:
                    fixture_missing += 1
                    fixture_manifest.append({**fx, "status": "missing"})
            metadata = {
                "task_id": task_id,
                "instance_id": row.get("instance_id"),
                "source_session_id": source_session_id(row),
                "business_task": row.get("business_task"),
                "big_class": row.get("big_class"),
                "subclass_id": row.get("subclass_id"),
                "subclass_name": row.get("subclass_name"),
                "skill_route": row.get("skill_route"),
                "expected_output_type": row.get("expected_output_type"),
                "constructed_at": now_iso(),
                "construction_source": "EnterpriseClawBench automated construction pipeline",
            }
            rules = {
                "evaluation": {"rule_based": ((row.get("evaluation") or {}).get("rule_based") or [])},
                "runtime_contract": row.get("runtime_contract") or {},
            }
            write_json(task_dir / "metadata.json", metadata)
            write_json(task_dir / "rules.json", rules)
            write_json(task_dir / "rubric.json", rubric_payload(row))
            write_json(task_dir / "fixture_manifest.json", fixture_manifest)
        summary = {"selected": len(rows), "pack_dir": str(pack_dir), "fixture_missing": fixture_missing}
        write_json(rec.stage_dir / "summary.json", summary)
        rec.add_output(rec.stage_dir / "summary.json")
        return rec.complete(summary)
