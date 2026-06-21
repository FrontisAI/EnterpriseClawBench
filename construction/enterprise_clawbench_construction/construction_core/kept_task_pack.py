"""Load audited kept-task directories as eval-task rows.

The kept120 audit pack is the post-redaction source of truth.  Each task lives
in one directory with prompt/rules/rubric/metadata plus optional fixtures/.
This adapter exposes the same row shape as the JSONL pipeline while preserving
direct local fixture paths so sandbox runs no longer need raw-session lookup.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any, Dict, Iterable, List

from .eval_task_compat import fixture_type_from_path


PROMPT_FENCE_RE = re.compile(r"```(?:text)?\s*\n(.*?)\n```", re.S)
URL_RE = re.compile(r"https?://[^\s\])}>\"`]+")


def read_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def extract_prompt(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    match = PROMPT_FENCE_RE.search(text)
    if match:
        return match.group(1).strip()
    lines = text.splitlines()
    if lines and lines[0].startswith("# "):
        lines = lines[1:]
    return "\n".join(lines).strip()


def extract_urls(text: str) -> List[str]:
    seen = set()
    urls: List[str] = []
    for raw in URL_RE.findall(text or ""):
        url = raw.rstrip(".,;，。；、")
        if url and url not in seen:
            seen.add(url)
            urls.append(url)
    return urls


def iter_task_dirs(pack_dir: Path) -> Iterable[Path]:
    for path in sorted(pack_dir.iterdir()):
        if path.is_dir() and (path / "prompt.md").exists():
            yield path


def fixture_records_from_dir(task_dir: Path) -> List[Dict[str, Any]]:
    fixtures_dir = task_dir / "fixtures"
    if not fixtures_dir.exists():
        return []
    records: List[Dict[str, Any]] = []
    for idx, path in enumerate(sorted(p for p in fixtures_dir.rglob("*") if p.is_file()), 1):
        rel = path.relative_to(fixtures_dir).as_posix()
        target_path = f"inputs/{rel}"
        records.append({
            "id": f"input_{idx:03d}",
            "role": "input",
            "type": fixture_type_from_path(path.name),
            "source_path": str(path),
            "target_path": target_path,
            "agent_visible_path": rel,
            "local_source_path": str(path),
            "file_name": path.name,
            "bytes": path.stat().st_size,
            "resolution": "task_pack_file",
        })
    return records


def task_dir_to_row(task_dir: Path) -> Dict[str, Any]:
    metadata = read_json(task_dir / "metadata.json", {})
    rules = read_json(task_dir / "rules.json", {})
    rubric = read_json(task_dir / "rubric.json", {})
    fixtures = fixture_records_from_dir(task_dir)
    prompt = extract_prompt(task_dir / "prompt.md")

    task_id = str(metadata.get("task_id") or task_dir.name.split("_", 1)[-1])
    instance_id = str(metadata.get("instance_id") or task_id.replace("fb-", "", 1))
    evaluation = dict(rules.get("evaluation") or {})
    evaluation.setdefault("rule_based", rules.get("rule_based") or [])

    row: Dict[str, Any] = {
        "task_id": task_id,
        "instance_id": instance_id,
        "source_session_id": str(metadata.get("source_session_id") or instance_id.split("_", 1)[0]),
        "business_task": metadata.get("business_task"),
        "big_class": metadata.get("big_class"),
        "subclass_id": metadata.get("subclass_id"),
        "subclass_name": metadata.get("subclass_name"),
        "agent_prompt": prompt,
        "urls": extract_urls(prompt),
        "input_fixture_paths": [item["target_path"] for item in fixtures],
        "fixtures": fixtures,
        "evaluation": evaluation,
        "semantic_rubric": rubric,
        "runtime_contract": rules.get("runtime_contract") or {},
        "task_pack": {
            "source": "kept_task_pack_dir",
            "task_dir": str(task_dir.resolve()),
            "pack_dir": str(task_dir.parent.resolve()),
        },
        "_fixture_source": "task_pack_dir",
    }
    return row


def read_task_pack_dir(pack_dir: Path) -> List[Dict[str, Any]]:
    pack_dir = pack_dir.expanduser().resolve()
    if not pack_dir.exists():
        raise FileNotFoundError(f"task pack dir does not exist: {pack_dir}")
    rows = [task_dir_to_row(path) for path in iter_task_dirs(pack_dir)]
    if not rows:
        raise ValueError(f"no task directories with prompt.md found under: {pack_dir}")
    return rows


def write_task_pack_jsonl(pack_dir: Path, out_path: Path) -> Dict[str, Any]:
    rows = read_task_pack_dir(pack_dir)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    return summarize_rows(rows, out_path)


def summarize_rows(rows: List[Dict[str, Any]], out_path: Path | None = None) -> Dict[str, Any]:
    fixture_count = sum(len(row.get("fixtures") or []) for row in rows)
    fixture_bytes = sum(
        int(item.get("bytes") or 0)
        for row in rows
        for item in row.get("fixtures") or []
    )
    summary = {
        "task_count": len(rows),
        "fixture_count": fixture_count,
        "fixture_bytes": fixture_bytes,
        "tasks_with_fixtures": sum(1 for row in rows if row.get("fixtures")),
    }
    if out_path is not None:
        summary["jsonl_path"] = str(out_path.resolve())
    return summary


def build_arg_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="Materialize audited kept-task pack directories to eval-task JSONL.")
    ap.add_argument("--input-dir", required=True)
    ap.add_argument("--out", default=None, help="Optional JSONL output path. If omitted, only prints a summary.")
    return ap


def main() -> int:
    args = build_arg_parser().parse_args()
    pack_dir = Path(args.input_dir)
    if args.out:
        summary = write_task_pack_jsonl(pack_dir, Path(args.out))
    else:
        summary = summarize_rows(read_task_pack_dir(pack_dir))
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
