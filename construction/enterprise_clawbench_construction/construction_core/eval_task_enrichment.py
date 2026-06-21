"""Enrich cleaned eval-task JSONL into ready-to-run eval task JSONL.

This module is intentionally scoped to the new
``outputs/instance_cleaning_v1`` pipeline. It does not read old trace
``expected_artifacts`` or reference outputs.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import re
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Protocol

CONSTRUCTION_ROOT = Path(__file__).resolve().parents[2]

from .output_contract import output_type_label
from .artifact_rules import artifact_rules
from ..io_utils import read_jsonl, write_jsonl
from .io_paths import default_extension, infer_file_type
from .json_utils import extract_json

DEFAULT_IN = CONSTRUCTION_ROOT / "construction_runs" / "default" / "09_deliverables" / "deliverables.jsonl"
DEFAULT_OUT = CONSTRUCTION_ROOT / "construction_runs" / "default" / "11_semantic_rubric" / "eval_tasks.ready.jsonl"
DEFAULT_OPENAI_BASE_URL = "https://www.dmxapi.cn/v1"

ALLOWED_OUTPUT_TYPES = {"markdown", "html", "spreadsheet", "presentation", "code", "json", "image", "file"}
ARTIFACT_RULE_KINDS = {
    "artifact_exists",
    "artifact_min_size",
    "artifact_type_match",
    "html_valid",
    "xlsx_openable",
    "xlsx_min_sheets",
    "pptx_openable",
    "pptx_min_slides",
    "pptx_max_slides",
    "python_compile",
    "artifact_count_by_type",
    "artifact_file_count_max",
    "artifact_min_size_by_type",
    "html_valid_by_type",
    "markdown_has_headers_by_type",
    "xlsx_openable_by_type",
    "xlsx_min_sheets_by_type",
    "pptx_openable_by_type",
    "pptx_min_slides_by_type",
    "pptx_max_slides_by_type",
    "python_compile_by_type",
}

LEGACY_SANDBOX_PATH_RE = re.compile(
    r"`?(?:/root|/workspace)/(?:inputs?|outputs?)(?:/[^`\s，。；;]*)?`?"
)

ENRICH_SYSTEM = """你是 EnterpriseClawBench 的评测规格生成器。
你只根据给定题面语义生成两个内容：
1. expected_outputs：本题是否应该要求本地交付物，以及交付物类型、数量、文件名约束。
2. rubric：逐任务 yes/no 语义评分项。

严格要求：
- 不要引用旧 trace、reference output 或原 agent 输出。
- 不要根据关键词机械判断；要理解题面真实意图。
- 如果题面适合纯文本回答，expected_outputs 输出空数组。
- 如果题面没有明确要求精确文件名，exact_filename_required 必须为 false。
- rubric 只评估语义、业务质量、输入理解和交付质量。
- rubric 不要包含文件是否存在、路径是否正确、文件名、可打开性、大小等程序检查项。
- rubric 必须具体贴合本题；简单题允许 3 条，最多 8 条，不要补空泛项。
- 只输出 JSON object，不要 Markdown。
"""


def output_path_for(item: Dict[str, Any], index: int) -> str:
    kind = str(item.get("type") or "file").lower()
    filename = str(item.get("filename") or "").strip()
    exact = bool(item.get("exact_filename_required"))
    if exact and filename:
        name = Path(filename).name
    else:
        name = f"result_{index:03d}.{default_extension(kind)}"
    return f"outputs/{name}"


def normalize_output_contract(items: Iterable[Dict[str, Any]]) -> List[Dict[str, Any]]:
    if isinstance(items, dict):
        if items.get("requires_artifact") is False or str(items.get("type") or "").lower() in {"", "none", "text", "answer"}:
            items = []
        else:
            items = [items]
    outputs: List[Dict[str, Any]] = []
    for item in items or []:
        kind = str(item.get("type") or "").lower().strip()
        if kind in {"", "none", "text", "answer"}:
            continue
        if kind not in ALLOWED_OUTPUT_TYPES:
            kind = "file"
        exact = bool(item.get("exact_filename_required"))
        filename = str(item.get("filename") or "").strip() or None
        min_count = max(1, int(item.get("min_count") or item.get("count") or 1))
        max_count_raw = item.get("max_count")
        max_count = int(max_count_raw) if max_count_raw not in (None, "") else max(3, min_count)
        if max_count < min_count:
            max_count = min_count
        normalized = {
            "id": item.get("id") or f"output_{len(outputs) + 1:03d}",
            "type": kind,
            "required": bool(item.get("required", True)),
            "min_count": min_count,
            "max_count": max_count,
            "exact_filename_required": exact,
            "filename": filename if exact else None,
            "path": output_path_for({"type": kind, "filename": filename, "exact_filename_required": exact}, len(outputs) + 1),
        }
        rationale = str(item.get("rationale") or "").strip()
        if rationale:
            normalized["rationale"] = rationale
        outputs.append(normalized)
    return outputs


def normalize_one_fixture_path(path: str) -> tuple[str, str]:
    raw = str(path or "").strip()
    if raw.startswith("/root/inputs/"):
        rel = raw[len("/root/inputs/"):].strip("/")
        return f"/root/inputs/{rel}", f"inputs/{Path(rel).name}"
    if raw.startswith("/root/input/"):
        rel = raw[len("/root/input/"):].strip("/")
        return f"/root/inputs/{rel}", f"inputs/{Path(rel).name}"
    if raw.startswith("inputs/"):
        rel = raw[len("inputs/"):].strip("/")
        return f"/root/inputs/{rel}", f"inputs/{rel}"
    rel = Path(raw).name
    return f"/root/inputs/{rel}", f"inputs/{rel}"


def normalize_fixture_paths(paths: Iterable[str]) -> List[Dict[str, Any]]:
    fixtures_by_target: Dict[str, Dict[str, Any]] = {}
    last_target: str | None = None
    for path in paths or []:
        raw = str(path or "").strip()
        if not raw:
            continue
        source, target = normalize_one_fixture_path(raw)
        if raw.startswith("inputs/"):
            fixtures_by_target.setdefault(target, {
                "id": f"input_{len(fixtures_by_target) + 1:03d}",
                "role": "input",
                "source_path": source,
                "target_path": target,
                "agent_visible_path": Path(target).name,
                "type": infer_file_type(target),
            })
            last_target = target
            continue
        if raw.startswith(("/root/inputs/", "/root/input/")) and last_target and Path(last_target).name == Path(target).name:
            fixtures_by_target[last_target]["source_path"] = source
            fixtures_by_target[last_target]["type"] = infer_file_type(source)
            last_target = None
            continue
        fixtures_by_target.setdefault(target, {
            "id": f"input_{len(fixtures_by_target) + 1:03d}",
            "role": "input",
            "source_path": source,
            "target_path": target,
            "agent_visible_path": Path(target).name,
            "type": infer_file_type(source),
        })
        last_target = None
    return list(fixtures_by_target.values())


def normalize_rubric(items: Iterable[Any]) -> List[str]:
    rubric: List[str] = []
    seen = set()
    for item in items or []:
        text = str(item or "").strip()
        if not text:
            continue
        if text not in seen:
            seen.add(text)
            rubric.append(text)
        if len(rubric) >= 8:
            break
    if len(rubric) < 3:
        raise ValueError(f"rubric has fewer than 3 task-specific items after normalization: {len(rubric)}")
    return rubric


SEMANTIC_RUBRIC_DIMENSIONS = [
    {
        "id": "grounded_accuracy",
        "name": "Grounded accuracy",
        "description": "Whether the answer or artifact is faithful to the task prompt and input materials, without unsupported fabrication.",
        "weight": 0.30,
    },
    {
        "id": "task_relevance",
        "name": "Task relevance",
        "description": "Whether the output directly addresses the user's requested business task and constraints.",
        "weight": 0.20,
    },
    {
        "id": "substantive_depth",
        "name": "Substantive depth",
        "description": "Whether the output covers the important details, reasoning, tradeoffs, and required content for the task.",
        "weight": 0.20,
    },
    {
        "id": "practical_utility",
        "name": "Practical utility",
        "description": "Whether the output is usable for the intended workplace scenario, decision, document, analysis, or deliverable.",
        "weight": 0.20,
    },
    {
        "id": "communication_quality",
        "name": "Communication quality",
        "description": "Whether the output is clearly organized, readable, and appropriate for the requested communication format.",
        "weight": 0.10,
    },
]


def build_semantic_rubric(items: List[str]) -> Dict[str, Any]:
    if not items:
        raise ValueError("semantic rubric requires at least one task-specific guidance item")
    return {
        "id": "semantic_rubric",
        "scale": {"min": 0.0, "max": 1.0},
        "aggregation": "weighted_mean",
        "dimensions": [
            {
                **dimension,
                "judge_guidance": list(items),
            }
            for dimension in SEMANTIC_RUBRIC_DIMENSIONS
        ],
    }


class RulePlugin(Protocol):
    id: str
    order: int

    def generate(self, expected_outputs: List[Dict[str, Any]], prompt_text: str) -> List[Dict[str, Any]]:
        ...


@dataclass
class ArtifactRulePlugin:
    id: str = "artifact_rules"
    order: int = 100

    def generate(self, expected_outputs: List[Dict[str, Any]], prompt_text: str) -> List[Dict[str, Any]]:
        expanded: List[Dict[str, Any]] = []
        for output in expected_outputs:
            count = max(1, int(output.get("min_count") or 1))
            for _ in range(count):
                expanded.append({
                    "id": output.get("id"),
                    "path": output.get("path") or output_path_for(output, len(expanded) + 1),
                    "type": output.get("type") or "file",
                    "public_name_required": bool(output.get("exact_filename_required")),
                })
        return artifact_rules(expanded, prompt_text=prompt_text)


def rule_plugins() -> List[RulePlugin]:
    return sorted([ArtifactRulePlugin()], key=lambda item: item.order)


def build_rule_based(expected_outputs: List[Dict[str, Any]], prompt_text: str) -> List[Dict[str, Any]]:
    rules: List[Dict[str, Any]] = []
    seen = set()
    for plugin in rule_plugins():
        for rule in plugin.generate(expected_outputs, prompt_text):
            key = json.dumps(rule, ensure_ascii=False, sort_keys=True)
            if key not in seen:
                seen.add(key)
                rules.append(rule)
    return rules


def rule_has_artifact_requirement(rule: Dict[str, Any]) -> bool:
    return str(rule.get("kind") or "") in ARTIFACT_RULE_KINDS


def build_public_output_requirements(rules: List[Dict[str, Any]]) -> List[str]:
    """Render only public delivery requirements from the actual hard rules."""
    loose_counts: Dict[str, int] = {}
    exact_paths: List[tuple[str, str]] = []
    for rule in rules or []:
        kind = str(rule.get("kind") or "")
        if kind == "artifact_count_by_type":
            output_type = str(rule.get("type") or "file").lower()
            loose_counts[output_type] = max(loose_counts.get(output_type, 0), int(rule.get("min") or 1))
        elif kind == "artifact_exists" and rule.get("exact") is True and rule.get("path"):
            path = str(rule.get("path"))
            exact_paths.append((path, infer_file_type(path)))

    requirements: List[str] = []
    for output_type, count in sorted(loose_counts.items()):
        label = output_type_label(output_type)
        spacer = " " if label[:1].isascii() else ""
        requirements.append(
            f"请生成 {count} 个{spacer}{label}。"
            "文件名可自定，但需与任务内容相关。"
        )
    for path, output_type in exact_paths:
        requirements.append(f"请生成 `{Path(path).name}`（{output_type_label(output_type)}）。")
    return requirements


def scrub_sandbox_paths_from_prompt(prompt: str) -> str:
    text = str(prompt or "").strip()
    def replace_path(match: re.Match) -> str:
        value = match.group(0).strip("`")
        parts = value.split("/", 3)
        kind = parts[2] if len(parts) > 2 else ""
        tail = parts[3] if len(parts) > 3 else ""
        if kind.startswith("input"):
            return Path(tail).name or "输入文件"
        return "输出文件"

    text = LEGACY_SANDBOX_PATH_RE.sub(replace_path, text)
    text = re.sub(r"[，,]?\s*写入\s+输出文件", "", text)
    text = re.sub(r"[，,]?\s*保存到\s+输出文件", "，保存为文件", text)
    text = re.sub(r"[，,]?\s*保存至\s+输出文件", "，保存为文件", text)
    text = re.sub(r"[，,]?\s*存储到\s+输出文件", "，保存为文件", text)
    text = re.sub(r"[，,]?\s*存储至\s+输出文件", "，保存为文件", text)
    text = re.sub(r"[，,]\s*保存为文件", "", text)
    text = re.sub(r"位于\s+输入文件", "位于输入材料中", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def rewrite_fixture_paths_in_prompt(prompt: str, fixtures: List[Dict[str, Any]]) -> str:
    text = str(prompt or "")
    for fixture in fixtures or []:
        visible = str(fixture.get("agent_visible_path") or "").strip()
        if not visible:
            continue
        source = str(fixture.get("source_path") or "").strip()
        target = str(fixture.get("target_path") or "").strip()
        if source and source != visible and source in text:
            text = text.replace(source, visible)
        elif target and target != visible and target in text:
            text = text.replace(target, visible)
    return text


def build_agent_prompt(benchmark_prompt: str,
                       fixtures: List[Dict[str, Any]],
                       public_output_requirements: List[str]) -> str:
    prompt = rewrite_fixture_paths_in_prompt(str(benchmark_prompt or "").strip(), fixtures)
    parts = [scrub_sandbox_paths_from_prompt(prompt)]
    if fixtures:
        lines = ["## 输入文件"]
        for fixture in fixtures:
            visible = fixture.get("target_path") or fixture.get("source_path") or fixture.get("agent_visible_path")
            lines.append(f"- {Path(str(visible or '')).name}")
        parts.append("\n".join(lines))
    if public_output_requirements:
        lines = ["## 交付要求", *public_output_requirements]
        lines.append("完成后请简短说明产物路径。")
        parts.append("\n".join(lines))
    return "\n\n".join(part for part in parts if part).strip()


def build_runtime_contract(rules: List[Dict[str, Any]]) -> Dict[str, Any]:
    return {
        "requires_file_output": any(rule_has_artifact_requirement(rule) for rule in rules),
        "input_mount": "inputs",
        "output_mount": "outputs",
        "filename_policy": "ascii_required",
    }


def normalize_enrichment(raw: Dict[str, Any], row: Dict[str, Any]) -> Dict[str, Any]:
    outputs = normalize_output_contract(raw.get("expected_outputs") or [])
    rubric = raw.get("rubric")
    if rubric is None:
        rubric = ((raw.get("evaluation") or {}).get("rubric") or [])
    rules = build_rule_based(outputs, str(row.get("benchmark_prompt") or ""))
    public_output_requirements = build_public_output_requirements(rules)
    if any(rule_has_artifact_requirement(rule) for rule in rules) and not public_output_requirements:
        raise ValueError("artifact rules exist but no public output requirements could be derived")
    return {
        "rubric": normalize_rubric(rubric),
        "rule_based": rules,
        "public_output_requirements": public_output_requirements,
        "runtime_contract": build_runtime_contract(rules),
    }


def build_llm_prompt(row: Dict[str, Any]) -> str:
    payload = {
        "task_id": row.get("task_id"),
        "benchmark_prompt": row.get("benchmark_prompt"),
        "business_task": row.get("business_task"),
        "intent_zh": row.get("intent_zh"),
        "big_class": row.get("big_class"),
        "subclass_id": row.get("subclass_id"),
        "subclass_name": row.get("subclass_name"),
        "input_fixture_paths": row.get("input_fixture_paths") or [],
        "urls": row.get("urls") or [],
    }
    return (
        "请为下面的 benchmark task 生成评测规格。\n"
        "输出 JSON schema：\n"
        "{\n"
        '  "expected_outputs": [{"type":"markdown|html|spreadsheet|presentation|code|json|image|file",'
        '"required":true,"min_count":1,"max_count":3,"exact_filename_required":false,'
        '"filename":null,"rationale":"..."}],\n'
        '  "rubric": ["是否...?"]\n'
        "}\n\n"
        f"task:\n{json.dumps(payload, ensure_ascii=False, indent=2)}"
    )


def call_openai_chat(api_key: str,
                     base_url: str,
                     model: str,
                     prompt: str,
                     *,
                     timeout: float,
                     max_tokens: int,
                     system_message: str = ENRICH_SYSTEM) -> str:
    endpoint = base_url.rstrip("/") + "/chat/completions"
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_message},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0,
        "max_tokens": max_tokens,
    }
    request = urllib.request.Request(
        endpoint,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")[:1000]
        raise RuntimeError(f"HTTP {exc.code}: {body}") from exc
    return str(data["choices"][0]["message"]["content"] or "")


def enrich_one(row: Dict[str, Any],
               *,
               api_key: str,
               base_url: str,
               model: str,
               timeout: float,
               max_attempts: int,
               dry_run: bool = False) -> Dict[str, Any]:
    if dry_run:
        raw = {
            "expected_outputs": [],
            "rubric": [
                "是否准确回应题面中的核心任务目标？",
                "是否正确使用题面、附件或链接提供的关键信息？",
                "是否避免编造题面中没有依据的关键事实？",
            ],
        }
        normalized = normalize_enrichment(raw, row)
        semantic_rubric = build_semantic_rubric(normalized["rubric"])
        fixtures = normalize_fixture_paths(row.get("input_fixture_paths") or [])
        return {
            **row,
            "fixtures": fixtures,
            "public_output_requirements": normalized["public_output_requirements"],
            "agent_prompt": build_agent_prompt(str(row.get("benchmark_prompt") or ""), fixtures, normalized["public_output_requirements"]),
            "runtime_contract": normalized["runtime_contract"],
            "semantic_rubric": semantic_rubric,
            "evaluation": {"rule_based": normalized["rule_based"], "rubric": normalized["rubric"]},
            "judge_config": {"artifact_digest": True},
        }

    last_error = None
    for attempt in range(1, max_attempts + 1):
        try:
            raw_text = call_openai_chat(
                api_key,
                base_url,
                model,
                build_llm_prompt(row),
                timeout=timeout,
                max_tokens=1800,
            )
            raw = extract_json(raw_text)
            normalized = normalize_enrichment(raw, row)
            semantic_rubric = build_semantic_rubric(normalized["rubric"])
            fixtures = normalize_fixture_paths(row.get("input_fixture_paths") or [])
            return {
                **row,
                "fixtures": fixtures,
                "public_output_requirements": normalized["public_output_requirements"],
                "agent_prompt": build_agent_prompt(str(row.get("benchmark_prompt") or ""), fixtures, normalized["public_output_requirements"]),
                "runtime_contract": normalized["runtime_contract"],
                "semantic_rubric": semantic_rubric,
                "evaluation": {
                    "rule_based": normalized["rule_based"],
                    "rubric": normalized["rubric"],
                },
                "judge_config": {"artifact_digest": True},
            }
        except Exception as exc:
            last_error = f"{type(exc).__name__}: {exc}"
            if attempt < max_attempts:
                time.sleep(min(2 * attempt, 8))
    raise RuntimeError(last_error or "unknown enrichment error")


def select_rows(rows: List[Dict[str, Any]], args: argparse.Namespace) -> List[Dict[str, Any]]:
    selected = rows
    if args.tasks:
        wanted = {item.strip() for item in args.tasks.split(",") if item.strip()}
        selected = [row for row in selected if str(row.get("task_id")) in wanted or str(row.get("instance_id")) in wanted]
    if args.big_class:
        selected = [row for row in selected if row.get("big_class") == args.big_class]
    if args.subclass_id:
        selected = [row for row in selected if row.get("subclass_id") == args.subclass_id]
    if args.limit is not None:
        selected = selected[: max(0, args.limit)]
    return selected


def run(args: argparse.Namespace) -> Dict[str, Any]:
    rows = list(read_jsonl(Path(args.input)))
    selected = select_rows(rows, args)
    if not selected:
        raise SystemExit("no eval tasks selected")
    api_key = args.api_key or os.environ.get(args.api_key_env)
    if not api_key and not args.dry_run:
        raise SystemExit(f"{args.api_key_env} is required unless --dry-run is set")

    output = Path(args.output)
    tmp_output = output.with_suffix(output.suffix + ".tmp")
    failures_path = output.with_name(output.stem + ".failed.jsonl")
    failures: List[Dict[str, Any]] = []
    enriched: List[Dict[str, Any]] = []
    print(f"[enrich_eval_tasks] selected={len(selected)} workers={args.workers} model={args.model} output={output}", flush=True)

    def task(row: Dict[str, Any]) -> Dict[str, Any]:
        return enrich_one(
            row,
            api_key=api_key or "",
            base_url=args.base_url,
            model=args.model,
            timeout=args.timeout,
            max_attempts=args.max_attempts,
            dry_run=args.dry_run,
        )

    if args.workers <= 1:
        for idx, row in enumerate(selected, 1):
            try:
                enriched.append(task(row))
                status = "ok"
            except Exception as exc:
                failures.append({"task_id": row.get("task_id"), "instance_id": row.get("instance_id"), "error": f"{type(exc).__name__}: {exc}"})
                status = "failed"
            if args.progress_every and idx % args.progress_every == 0:
                print(f"[{idx}/{len(selected)}] {row.get('task_id')} {status}", flush=True)
    else:
        with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as executor:
            future_to_row = {executor.submit(task, row): row for row in selected}
            for idx, future in enumerate(concurrent.futures.as_completed(future_to_row), 1):
                row = future_to_row[future]
                try:
                    enriched.append(future.result())
                    status = "ok"
                except Exception as exc:
                    failures.append({"task_id": row.get("task_id"), "instance_id": row.get("instance_id"), "error": f"{type(exc).__name__}: {exc}"})
                    status = "failed"
                if args.progress_every and idx % args.progress_every == 0:
                    print(f"[{idx}/{len(selected)}] {row.get('task_id')} {status} ok={len(enriched)} failed={len(failures)}", flush=True)

    if failures and not args.allow_failures:
        write_jsonl(failures_path, failures)
        raise SystemExit(f"enrichment failed for {len(failures)} tasks; see {failures_path}")
    selected_order = {str(row.get("task_id")): idx for idx, row in enumerate(selected)}
    enriched.sort(key=lambda row: selected_order.get(str(row.get("task_id")), 10**9))
    write_jsonl(tmp_output, enriched)
    tmp_output.replace(output)
    if failures:
        write_jsonl(failures_path, failures)
    elif failures_path.exists():
        failures_path.unlink()
    summary = {"input": str(args.input), "output": str(output), "selected": len(selected), "enriched": len(enriched), "failed": len(failures)}
    print(json.dumps(summary, ensure_ascii=False, indent=2), flush=True)
    return summary


def build_arg_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="Enrich step-12 eval_tasks JSONL into ready-to-run tasks with agent_prompt, fixtures, rules, and rubric.")
    ap.add_argument("--input", default=str(DEFAULT_IN))
    ap.add_argument("--output", default=str(DEFAULT_OUT))
    ap.add_argument("--tasks", default=None, help="comma-separated task_id or instance_id filter")
    ap.add_argument("--big-class", default=None)
    ap.add_argument("--subclass-id", default=None)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--model", default="gpt-4o-mini")
    ap.add_argument("--base-url", default=DEFAULT_OPENAI_BASE_URL)
    ap.add_argument("--api-key", default=None)
    ap.add_argument("--api-key-env", default="DMX_API_KEY")
    ap.add_argument("--timeout", type=float, default=90)
    ap.add_argument("--max-attempts", type=int, default=4)
    ap.add_argument("--progress-every", type=int, default=20)
    ap.add_argument("--allow-failures", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    return ap


def main() -> int:
    run(build_arg_parser().parse_args())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
