from __future__ import annotations

import argparse
import json
import os
import re
from pathlib import Path
from typing import Any

from .artifacts import artifact_files, route_for_artifacts
from .evidence import (
    EvidenceItem,
    configure_playwright_browsers,
    evidence_manifest,
    prepare_text_evidence,
    prepare_visual_evidence,
    text_evidence_block,
)
from .io_utils import write_json
from .judge_client import call_openai_compatible_chat
from .report import choose_main_score
from .rules import required_artifact_missing, score_rules

SEMANTIC_DIMENSIONS = [
    {"id": "grounded_accuracy", "weight": 0.30},
    {"id": "task_relevance", "weight": 0.20},
    {"id": "substantive_depth", "weight": 0.20},
    {"id": "practical_utility", "weight": 0.20},
    {"id": "communication_quality", "weight": 0.10},
]


def judge_case(task: dict[str, Any], case_dir: Path, args: argparse.Namespace) -> dict[str, Any]:
    configure_playwright_browsers(getattr(args, "playwright_browsers_path", None))
    artifacts_dir = case_dir / "artifacts"
    files = artifact_files(artifacts_dir, limit=args.max_output_files)
    visual_required = route_for_artifacts(files) == "visual"
    rule_score = score_rules(task, case_dir)

    text_result = None
    visual_result = None
    if visual_required:
        visual_result = _run_visual_judge(task, case_dir, files, args)
    elif args.run_text_judge:
        text_result = _run_text_judge(task, case_dir, files, args)

    main = choose_main_score(
        visual_required=visual_required,
        text_judge=text_result,
        visual_judge=visual_result,
    )
    result = {
        "task_id": str(task.get("task_id") or case_dir.name),
        "case_dir": str(case_dir),
        "visual_required": visual_required,
        "artifact_files": [str(p) for p in files],
        "rule_score": rule_score,
        "text_judge": text_result,
        "visual_judge": visual_result,
        **main,
    }
    if required_artifact_missing(task, case_dir):
        result["artifact_gate_reason"] = "required_artifact_missing"
        result["main_formal_score"] = 0.0
    else:
        result["artifact_gate_reason"] = None
        result["main_formal_score"] = result.get("main_score")
    write_json(case_dir / "enterprise_clawbench_judge_result.json", result)
    return result


def _run_text_judge(task: dict[str, Any], case_dir: Path, files: list[Path], args: argparse.Namespace) -> dict[str, Any]:
    judge_dir = case_dir / args.text_judge_name
    judge_dir.mkdir(parents=True, exist_ok=True)
    response = (case_dir / "response.txt").read_text(encoding="utf-8", errors="replace") if (case_dir / "response.txt").exists() else ""
    prepared = prepare_text_evidence(files, max_text_chars=args.max_output_text_chars)
    prompt = build_text_prompt(task, response, prepared)
    (judge_dir / "semantic_judge_prompt.txt").write_text(prompt, encoding="utf-8")
    write_json(judge_dir / "prepared_output_evidence.json", evidence_manifest(
        _policy(args), files, prepared, [], "text", args.text_judge_model
    ))
    api = _call_judge(prompt, [], args.text_judge_model, args)
    write_json(judge_dir / "semantic_judge_api_response.json", api)
    result = _parse_api_to_result(api, task, args.text_judge_model, "text", judge_dir)
    write_json(judge_dir / "semantic_judge_result.json", result)
    return result


def _run_visual_judge(task: dict[str, Any], case_dir: Path, files: list[Path], args: argparse.Namespace) -> dict[str, Any]:
    judge_dir = case_dir / args.visual_judge_name
    asset_dir = judge_dir / "_derived_assets"
    prepared, warnings = prepare_visual_evidence(
        files,
        asset_dir=asset_dir,
        max_pages=args.max_output_pages,
        max_images=args.max_output_images,
        max_text_chars=args.max_output_text_chars,
    )
    judge_dir.mkdir(parents=True, exist_ok=True)
    prompt = build_visual_prompt(task, files)
    (judge_dir / "semantic_judge_prompt.txt").write_text(prompt, encoding="utf-8")
    write_json(judge_dir / "prepared_output_evidence.json", evidence_manifest(
        _policy(args), files, prepared, warnings, "visual", args.visual_judge_model
    ))
    image_urls = [item.content for item in prepared if item.input_kind == "image"]
    if not image_urls:
        result = {
            "enabled": True,
            "judge_model": args.visual_judge_model,
            "judge_route": "visual",
            "semantic_score": None,
            "formal_score": None,
            "parse_error": "visual_image_evidence_unavailable",
            "evidence_warnings": warnings,
            "judge_dir": str(judge_dir),
        }
        write_json(judge_dir / "semantic_judge_result.json", result)
        return result
    api = _call_judge(prompt, image_urls, args.visual_judge_model, args)
    write_json(judge_dir / "semantic_judge_api_response.json", api)
    result = _parse_api_to_result(api, task, args.visual_judge_model, "visual", judge_dir)
    result["evidence_warnings"] = warnings
    write_json(judge_dir / "semantic_judge_result.json", result)
    return result


def build_text_prompt(task: dict[str, Any], response: str, evidence: list[EvidenceItem]) -> str:
    return _base_prompt(task, route="text") + f"""
<MODEL_OUTPUT>
{_compact(response, 12000)}
</MODEL_OUTPUT>

<TEXT_ARTIFACT_EVIDENCE>
{text_evidence_block(evidence)}
</TEXT_ARTIFACT_EVIDENCE>
"""


def build_visual_prompt(task: dict[str, Any], files: list[Path]) -> str:
    artifact_block = "\n".join(f"- {path.name}" for path in files) if files else "- none"
    return _base_prompt(task, route="visual") + f"""
<OUTPUT_ARTIFACTS>
{artifact_block}
</OUTPUT_ARTIFACTS>

注意：本轮评分只依据上传的截图/图片证据和题面，不依据 agent 的自然语言回复。
"""


def _base_prompt(task: dict[str, Any], *, route: str) -> str:
    route_desc = "多模态产物" if route == "visual" else "文本输出和文本产物"
    return f"""你是企业 agent benchmark 的{route_desc}质量评审员。请严格判断交付物是否真正完成任务。

只输出 JSON object，不要 Markdown。格式：
{{
  "scores": {{
    "grounded_accuracy": 0.0,
    "task_relevance": 0.0,
    "substantive_depth": 0.0,
    "practical_utility": 0.0,
    "communication_quality": 0.0
  }},
  "comments": {{
    "grounded_accuracy": "一句话",
    "task_relevance": "一句话",
    "substantive_depth": "一句话",
    "practical_utility": "一句话",
    "communication_quality": "一句话"
  }},
  "comment": "一句话总结"
}}

<TASK_PROMPT>
{_compact(str(task.get("agent_prompt") or task.get("benchmark_prompt") or ""), 5000)}
</TASK_PROMPT>

<RUBRIC>
{json.dumps(_compact_rubric(task), ensure_ascii=False, indent=2)}
</RUBRIC>
"""


def _compact_rubric(task: dict[str, Any]) -> list[dict[str, Any]]:
    rubric = task.get("semantic_rubric") or task.get("semantic_rubric_v3") or {}
    by_id = {row.get("id"): row for row in rubric.get("dimensions", []) if isinstance(row, dict)}
    out = []
    for dim in SEMANTIC_DIMENSIONS:
        row = by_id.get(dim["id"], {})
        guidance = row.get("judge_guidance") or row.get("task_specific_focus") or row.get("description") or ""
        out.append({"id": dim["id"], "weight": dim["weight"], "guidance": guidance})
    return out


def _call_judge(prompt: str, image_urls: list[str], model: str, args: argparse.Namespace) -> dict[str, Any]:
    api_key = os.environ.get(args.api_key_env)
    if not api_key:
        return {"success": False, "error": f"{args.api_key_env} not set"}
    return call_openai_compatible_chat(
        api_key=api_key,
        base_url=args.base_url,
        model=model,
        prompt=prompt,
        image_data_urls=image_urls,
        max_tokens=args.max_tokens,
        timeout=args.timeout,
    )


def _parse_api_to_result(api: dict[str, Any], task: dict[str, Any], model: str, route: str, judge_dir: Path) -> dict[str, Any]:
    raw_answer = str(api.get("answer") or "")
    parsed, error = _parse_answer(raw_answer) if api.get("success") else ({}, str(api.get("error") or "api_failed"))
    score_components = _score_components(parsed) if error is None else None
    semantic_score = None if score_components is None else score_components["semantic_score"]
    return {
        "enabled": True,
        "task_id": task.get("task_id"),
        "judge_model": model,
        "judge_route": route,
        "parsed": parsed,
        "score_components": score_components,
        "semantic_score": semantic_score,
        "formal_score": semantic_score,
        "parse_error": error,
        "raw_answer": raw_answer,
        "judge_dir": str(judge_dir),
        "usage": _usage(api),
    }


def _parse_answer(raw: str) -> tuple[dict[str, Any], str | None]:
    try:
        obj = json.loads(_extract_json_object(raw))
    except Exception as exc:
        recovered = _recover_judge_object_from_invalid_json(raw)
        if recovered is None:
            return {}, f"{type(exc).__name__}: {exc}"
        obj = recovered
    else:
        obj["parse_recovery_method"] = "strict_json"
        obj["parse_warnings"] = []
    scores = obj.get("scores")
    if not isinstance(scores, dict):
        return obj, "scores_missing_or_not_object"
    normalized = {}
    for dim in SEMANTIC_DIMENSIONS:
        try:
            value = float(scores[dim["id"]])
        except Exception:
            return obj, f"score_invalid:{dim['id']}"
        if not 0.0 <= value <= 1.0:
            return obj, f"score_out_of_range:{dim['id']}"
        normalized[dim["id"]] = value
    obj["scores"] = normalized
    return obj, None


def _recover_judge_object_from_invalid_json(raw: str) -> dict[str, Any] | None:
    scores: dict[str, float] = {}
    for dim in SEMANTIC_DIMENSIONS:
        pattern = rf'"{re.escape(dim["id"])}"\s*:\s*([01](?:\.\d+)?)'
        match = re.search(pattern, raw)
        if not match:
            return None
        value = float(match.group(1))
        if not 0.0 <= value <= 1.0:
            return None
        scores[dim["id"]] = value

    comments: dict[str, str] = {}
    warnings: list[str] = []
    comments_block = _extract_named_object_body(raw, "comments") or raw
    for dim in SEMANTIC_DIMENSIONS:
        value = _extract_string_field(comments_block, dim["id"])
        if value is None:
            warnings.append(f"comment_missing:{dim['id']}")
            continue
        comments[dim["id"]] = value
    summary = _extract_string_field(raw, "comment")
    if summary is None:
        summary = ""
        warnings.append("comment_missing:summary")

    method = "local_json_repair" if not warnings else "field_extract_fallback"
    return {
        "scores": scores,
        "comments": comments,
        "comment": summary,
        "parse_recovery_method": method,
        "parse_warnings": warnings,
        "recovered_from_invalid_json": True,
    }


def _extract_named_object_body(raw: str, key: str) -> str | None:
    pattern = re.compile(
        rf'"{re.escape(key)}"\s*:\s*\{{(?P<body>[\s\S]*?)\}}\s*(?:,|\n\s*\}})',
        re.MULTILINE,
    )
    match = pattern.search(raw)
    return match.group("body") if match else None


def _extract_string_field(raw: str, key: str) -> str | None:
    pattern = re.compile(
        rf'"{re.escape(key)}"\s*:\s*"(?P<value>[\s\S]*?)"\s*(?:,)?\s*(?=\n\s*(?:"[^"]+"\s*:|\}})|\s*$)',
        re.MULTILINE,
    )
    matches = list(pattern.finditer(raw))
    if not matches:
        return None
    value = matches[-1].group("value")
    return _unescape_jsonish_string(value)


def _unescape_jsonish_string(value: str) -> str:
    return (
        value
        .replace(r"\/", "/")
        .replace(r"\"", '"')
        .replace(r"\n", "\n")
        .replace(r"\t", "\t")
        .replace(r"\r", "\r")
        .replace(r"\\", "\\")
    )


def _score_components(parsed: dict[str, Any]) -> dict[str, Any]:
    scores = parsed.get("scores") or {}
    total = 0.0
    weight_sum = 0.0
    for dim in SEMANTIC_DIMENSIONS:
        total += dim["weight"] * float(scores.get(dim["id"], 0.0))
        weight_sum += dim["weight"]
    return {"semantic_score": total / weight_sum if weight_sum else 0.0, "dimension_scores_0_1": scores}


def _extract_json_object(text: str) -> str:
    stripped = text.strip()
    if stripped.startswith("{") and stripped.endswith("}"):
        return stripped
    start = stripped.find("{")
    end = stripped.rfind("}")
    if start < 0 or end < start:
        raise ValueError("no JSON object found")
    return stripped[start:end + 1]


def _compact(text: str, max_chars: int) -> str:
    return text if len(text) <= max_chars else text[:max_chars] + f"\n...[truncated {len(text) - max_chars} chars]"


def _usage(api: dict[str, Any]) -> dict[str, Any]:
    raw = api.get("raw") if isinstance(api.get("raw"), dict) else {}
    usage = raw.get("usage") if isinstance(raw.get("usage"), dict) else {}
    return {"totals": usage}


def _policy(args: argparse.Namespace) -> dict[str, Any]:
    return {
        "max_output_images": args.max_output_images,
        "max_output_pages": args.max_output_pages,
        "max_output_text_chars": args.max_output_text_chars,
    }
