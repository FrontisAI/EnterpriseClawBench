from __future__ import annotations

import concurrent.futures
import json
import os
import time
from pathlib import Path
from typing import Any

from ..config import require_api_key, run_dir
from ..construction_core.eval_task_enrichment import build_semantic_rubric, call_openai_chat
from ..construction_core.json_utils import extract_json
from ..evidence.multimodal_prepare import prepare_input_evidence
from ..io_utils import count_jsonl, read_jsonl, write_json, write_jsonl
from ..manifest import StageRecorder
from .common import task_id_for


RUBRIC_SYSTEM = """你是 EnterpriseClawBench 的 semantic rubric maker。
你必须基于题面、输入 evidence、交付要求和 hard rules，为固定五个评测维度生成本题特异的 judge guidance。
不要生成 yes/no 程序检查项；文件存在、可打开、大小、格式等已经由 hard rules 负责。
只输出 JSON object。"""


def stage_11_semantic_rubric(cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    root = run_dir(cfg)
    src = root / "10_rules" / "tasks_with_rules.jsonl"
    with StageRecorder(root, "11_semantic_rubric", cfg, force=force) as rec:
        rec.add_input(src)
        rows = read_jsonl(src)
        rr = cfg.get("semantic_rubric") or cfg.get("rules_rubrics") or {}
        evidence_dir = rec.stage_dir / "prepared_input_evidence"
        raw_dir = rec.stage_dir / "raw_responses"
        failures: list[dict[str, Any]] = []

        api_key = ""
        if not rr.get("dry_run", False):
            api_key = require_api_key(cfg)
        workers = max(1, int(rr.get("workers") or 1))

        def task(row: dict[str, Any]) -> dict[str, Any]:
            evidence = prepare_input_evidence(row, cfg, evidence_dir)
            task_id = task_id_for(row)
            write_json(evidence_dir / f"{_safe(task_id)}.json", evidence)
            if rr.get("dry_run", False):
                guidance = default_guidance(row, evidence)
                raw_response = {"dry_run": True, "guidance": guidance}
            else:
                guidance, raw_response = generate_guidance(row, evidence, cfg, api_key, rr)
            write_json(raw_dir / f"{_safe(task_id)}.json", raw_response)
            return {**row, "semantic_rubric": build_semantic_rubric(guidance)}

        out_rows: list[dict[str, Any]] = []
        if workers == 1:
            for row in rows:
                try:
                    out_rows.append(task(row))
                except Exception as exc:
                    failures.append(failure_row(row, exc))
        else:
            with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
                future_to_row = {executor.submit(task, row): row for row in rows}
                for future in concurrent.futures.as_completed(future_to_row):
                    row = future_to_row[future]
                    try:
                        out_rows.append(future.result())
                    except Exception as exc:
                        failures.append(failure_row(row, exc))
        order = {task_id_for(row): idx for idx, row in enumerate(rows)}
        out_rows.sort(key=lambda row: order.get(task_id_for(row), 10**9))
        out_path = rec.stage_dir / "eval_tasks.ready.jsonl"
        failed_path = rec.stage_dir / "semantic_rubric_failed.jsonl"
        write_jsonl(out_path, out_rows)
        if failures:
            write_jsonl(failed_path, failures)
        elif failed_path.exists():
            failed_path.unlink()
        summary = {"input": count_jsonl(src), "output": len(out_rows), "failed": len(failures)}
        write_json(rec.stage_dir / "summary.json", summary)
        rec.add_output(out_path)
        rec.add_output(rec.stage_dir / "summary.json")
        if failures and not rr.get("allow_failures", False):
            raise RuntimeError(f"semantic rubric generation failed for {len(failures)} tasks; see {failed_path}")
        return rec.complete(summary)


def generate_guidance(
    row: dict[str, Any],
    evidence: dict[str, Any],
    cfg: dict[str, Any],
    api_key: str,
    rr: dict[str, Any],
) -> tuple[list[str], dict[str, Any]]:
    prompt = build_prompt(row, evidence)
    last_error: Exception | None = None
    for attempt in range(1, int(rr.get("max_attempts") or 1) + 1):
        try:
            text = call_openai_chat(
                api_key,
                str(cfg.get("llm", {}).get("base_url") or "https://www.dmxapi.cn/v1"),
                str(rr.get("model") or "claude-sonnet-4-6"),
                prompt,
                timeout=float(rr.get("timeout") or 120.0),
                max_tokens=1800,
                system_message=RUBRIC_SYSTEM,
            )
            obj = extract_json(text)
            guidance = [str(item).strip() for item in obj.get("judge_guidance") or [] if str(item).strip()]
            if len(guidance) < 3:
                raise ValueError("judge_guidance must contain at least 3 items")
            return guidance[:8], {"attempt": attempt, "response_text": text, "parsed": obj}
        except Exception as exc:
            last_error = exc
            if attempt < int(rr.get("max_attempts") or 1):
                time.sleep(min(2 * attempt, 8))
    raise RuntimeError(f"{type(last_error).__name__}: {last_error}")


def build_prompt(row: dict[str, Any], evidence: dict[str, Any]) -> str:
    payload = {
        "task_id": task_id_for(row),
        "benchmark_prompt": row.get("benchmark_prompt"),
        "agent_prompt": row.get("agent_prompt"),
        "big_class": row.get("big_class"),
        "subclass_id": row.get("subclass_id"),
        "subclass_name": row.get("subclass_name"),
        "skill_route": row.get("skill_route"),
        "expected_outputs": row.get("expected_outputs") or [],
        "rule_based": ((row.get("evaluation") or {}).get("rule_based") or []),
        "input_evidence": evidence,
    }
    return (
        "请为下面任务生成 3-8 条 task-specific judge_guidance，用于固定五维 semantic rubric。\n"
        "guidance 应覆盖输入证据忠实性、任务目标、深度、实用性、表达质量。\n"
        "不要写文件是否存在、路径、大小、可打开性等程序校验。\n\n"
        "输出 JSON schema:\n"
        '{"judge_guidance":["..."]}\n\n'
        f"{json.dumps(payload, ensure_ascii=False, indent=2)}"
    )


def default_guidance(row: dict[str, Any], evidence: dict[str, Any]) -> list[str]:
    has_evidence = bool(evidence.get("files"))
    task = str(row.get("benchmark_prompt") or row.get("agent_prompt") or "任务")
    base = [
        f"输出应准确回应本题核心目标：{task[:120]}",
        "输出应忠实使用题面和输入材料中的关键信息，避免编造未给出的事实。",
        "输出应覆盖用户请求中的主要约束、交付内容和业务背景。",
        "输出应具有可直接用于工作场景的结构、细节和实用性。",
        "输出应组织清晰、表达专业，并与要求的交付格式相匹配。",
    ]
    if has_evidence:
        base.insert(1, "如存在输入文件或截图证据，输出应正确理解并引用其中的关键内容。")
    return base[:8]


def failure_row(row: dict[str, Any], exc: Exception) -> dict[str, Any]:
    return {"task_id": task_id_for(row), "instance_id": row.get("instance_id"), "error": f"{type(exc).__name__}: {exc}"}


def _safe(value: str) -> str:
    return "".join(ch if ch.isalnum() or ch in "-_." else "_" for ch in value)[:160]
