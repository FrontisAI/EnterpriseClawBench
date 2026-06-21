from __future__ import annotations

import time
import traceback
from argparse import Namespace
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

from .open_sandbox_client import OpenSandboxClient, chat_extra_fields, parse_history_usage
from .task_io import (
    append_jsonl,
    build_prompt,
    completed_case_exists,
    fixture_uploads,
    output_dir_for_task,
    prepare_case_dir,
    read_jsonl,
    task_id,
    visual_image_paths,
    write_json,
)


def run_case(row: dict[str, Any], args: Namespace, *, chat_cls: Any | None = None) -> dict[str, Any]:
    out_dir = Path(args.out_dir)
    case_dir = prepare_case_dir(out_dir, row, clean_failed=bool(args.clean_failed))
    result_path = case_dir / "result.json"
    if args.skip_existing and completed_case_exists(case_dir):
        return {"task_id": task_id(row), "status": "skipped_existing", "run_dir": str(case_dir)}

    record: dict[str, Any] = {
        "task_id": task_id(row),
        "status": "running",
        "agent": args.agent,
        "model": args.model,
        "run_dir": str(case_dir),
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "source_session_id": row.get("source_session_id"),
    }
    client: OpenSandboxClient | None = None
    started = time.time()
    try:
        uploads, missing = fixture_uploads(row)
        record["fixtures"] = {"upload_count": len(uploads), "missing": missing}
        if missing:
            record.update({"status": "failed", "error": "missing fixture"})
            return record

        client = OpenSandboxClient(
            agent=args.agent,
            model=args.model,
            base_url=args.base_url,
            api_key_env=args.sandbox_api_key_env,
            timeout=args.timeout,
            chat_timeout=args.chat_timeout,
            memory=args.memory,
            cpu=args.cpu,
            chat_cls=chat_cls,
        )
        upload_records = [client.upload(item["local_path"], item["remote_path"]) | {"id": item["id"], "type": item.get("type")} for item in uploads]
        record["upload"] = {"file_count": len(upload_records), "records": upload_records, "sandbox_id": client.sandbox_id}

        image_paths = visual_image_paths(upload_records)
        prompt = build_prompt(row, upload_records)
        (case_dir / "prompt.txt").write_text(prompt, encoding="utf-8")
        extra = chat_extra_fields(args.agent, args.model, image_paths)
        record["chat_extra_fields"] = extra
        reply = client.run_chat(prompt, extra_fields=extra)
        write_json(case_dir / "raw_api_response.json", reply["raw_reply"])
        record["run"] = {k: v for k, v in reply.items() if k != "raw_reply"}
        if reply.get("exit_code") not in (None, 0):
            raise RuntimeError(f"open-sandbox chat exited with nonzero exit_code={reply.get('exit_code')}")
        response_text = str(reply.get("text") or "").strip()
        if not response_text:
            raise RuntimeError("open-sandbox chat returned empty response text")
        (case_dir / "response.txt").write_text(response_text + "\n", encoding="utf-8")

        download = client.download_tree(output_dir_for_task(row), case_dir / "artifacts", max_depth=args.download_max_depth)
        record["download"] = download
        history = client.download_history(args.agent, case_dir) if args.download_history else {"attempted": False, "status": "disabled"}
        record["history"] = history
        usage = reply.get("usage") or {"usage_entry_count": 0, "totals": {}}
        if history.get("status") == "completed":
            history_usage = parse_history_usage(Path(history["path"]), case_dir / "token_usage.json")
            if history_usage.get("usage_entry_count"):
                usage = history_usage
        else:
            write_json(case_dir / "token_usage.json", usage)
        record["usage"] = usage
        record["status"] = "completed"
        return record
    except Exception as exc:
        record["status"] = "failed"
        record["error"] = f"{type(exc).__name__}: {exc}"
        record["traceback"] = traceback.format_exc()
        return record
    finally:
        record["elapsed_sec"] = time.time() - started
        if client is not None:
            record["cleanup"] = client.close(kill=bool(args.kill_sandbox))
        write_json(result_path, record)


def run_tasks(args: Namespace, *, chat_cls: Any | None = None) -> dict[str, Any]:
    rows = read_jsonl(Path(args.tasks))
    if args.limit is not None:
        rows = rows[: int(args.limit)]
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    write_json(out_dir / "sandbox_plan.json", {
        "tasks": str(Path(args.tasks).resolve()),
        "out_dir": str(out_dir.resolve()),
        "agent": args.agent,
        "model": args.model,
        "workers": args.workers,
        "case_count": len(rows),
        "skip_existing": bool(getattr(args, "skip_existing", True)),
    })
    results_path = out_dir / "sandbox_results.jsonl"
    if results_path.exists() and not args.append_results:
        results_path.unlink()

    counts: dict[str, int] = {}
    if args.dry_run:
        summary = {"status": "dry_run", "planned": len(rows), "counts": {"planned": len(rows)}}
        write_json(out_dir / "sandbox_summary.json", summary)
        return summary

    with ThreadPoolExecutor(max_workers=max(1, int(args.workers))) as executor:
        futures = [executor.submit(run_case, row, args, chat_cls=chat_cls) for row in rows]
        for future in as_completed(futures):
            result = future.result()
            append_jsonl(results_path, result)
            status = str(result.get("status") or "unknown")
            counts[status] = counts.get(status, 0) + 1
    summary = {"status": "completed", "planned": len(rows), "counts": counts}
    write_json(out_dir / "sandbox_summary.json", summary)
    return summary
