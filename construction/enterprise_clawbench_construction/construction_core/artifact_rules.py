from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List

from .output_contract import output_requires_exact_name


REGISTERED_RULE_KINDS = {
    "min_length",
    "no_error_traceback",
    "no_unresolved_placeholder",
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
    "has_markdown_headers",
    "contains_normalized",
}


def min_size_for_type(kind: str) -> int:
    return {
        "html": 1000,
        "markdown": 500,
        "spreadsheet": 1000,
        "presentation": 5000,
        "code": 200,
        "json": 100,
        "image": 1000,
        "file": 200,
    }.get(str(kind or "file").lower(), 200)


def slide_bounds_from_text(text: str) -> tuple[int | None, int | None]:
    import re

    text = str(text or "")
    patterns = [
        r"(\d{1,2})\s*[-~—至到]\s*(\d{1,2})\s*页",
        r"(\d{1,2})\s*页\s*[-~—至到]\s*(\d{1,2})\s*页",
    ]
    for pattern in patterns:
        m = re.search(pattern, text)
        if m:
            low = int(m.group(1))
            high = int(m.group(2))
            return min(low, high), max(low, high)
    return None, None


def artifact_rules(outputs: List[Dict[str, Any]], prompt_text: str = "") -> List[Dict[str, Any]]:
    rules: List[Dict[str, Any]] = [
        {"kind": "min_length", "chars": 50},
        {"kind": "no_error_traceback"},
        {"kind": "no_unresolved_placeholder"},
    ]
    min_slides, max_slides = slide_bounds_from_text(prompt_text)
    loose_type_counts: Dict[str, int] = {}
    for item in outputs:
        path = item.get("path")
        if not path:
            continue
        kind = (item.get("type") or "file").lower()
        exact_name = output_requires_exact_name(item, prompt_text)
        if exact_name:
            rules.extend([
                {"kind": "artifact_exists", "path": path, "exact": True},
                {"kind": "artifact_min_size", "path": path, "bytes": min_size_for_type(kind), "exact": True},
                {"kind": "artifact_type_match", "path": path, "type": kind, "exact": True},
            ])
        else:
            loose_type_counts[kind] = loose_type_counts.get(kind, 0) + 1
            rules.append({"kind": "artifact_min_size_by_type", "type": kind, "bytes": min_size_for_type(kind)})
        if kind == "html":
            rules.append(
                {"kind": "html_valid", "path": path, "min_body_chars": 200, "exact": True}
                if exact_name else
                {"kind": "html_valid_by_type", "type": kind, "min_body_chars": 200}
            )
        elif kind == "markdown":
            rules.append({"kind": "markdown_has_headers_by_type", "type": kind, "min_headers": 1})
        elif kind == "spreadsheet":
            if exact_name:
                rules.extend([
                    {"kind": "xlsx_openable", "path": path, "exact": True},
                    {"kind": "xlsx_min_sheets", "path": path, "sheets": 1, "exact": True},
                ])
            else:
                rules.extend([
                    {"kind": "xlsx_openable_by_type", "type": kind},
                    {"kind": "xlsx_min_sheets_by_type", "type": kind, "sheets": 1},
                ])
        elif kind == "presentation":
            if exact_name:
                rules.extend([
                    {"kind": "pptx_openable", "path": path, "exact": True},
                    {"kind": "pptx_min_slides", "path": path, "slides": min_slides or 1, "exact": True},
                ])
            else:
                rules.extend([
                    {"kind": "pptx_openable_by_type", "type": kind},
                    {"kind": "pptx_min_slides_by_type", "type": kind, "slides": min_slides or 1},
                ])
            if max_slides:
                rules.append(
                    {"kind": "pptx_max_slides", "path": path, "slides": max_slides, "exact": True}
                    if exact_name else
                    {"kind": "pptx_max_slides_by_type", "type": kind, "slides": max_slides}
                )
        elif kind == "code" and Path(path).suffix.lower() == ".py":
            rules.append(
                {"kind": "python_compile", "path": path, "exact": True}
                if exact_name else
                {"kind": "python_compile_by_type", "type": kind}
            )
    for kind, count in sorted(loose_type_counts.items()):
        rules.append({"kind": "artifact_count_by_type", "type": kind, "min": count})
    return dedupe_rules(rules)


def dedupe_rules(rules: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    import json

    out: List[Dict[str, Any]] = []
    seen = set()
    for rule in rules:
        key = json.dumps(rule, ensure_ascii=False, sort_keys=True)
        if key not in seen:
            seen.add(key)
            out.append(rule)
    return out
