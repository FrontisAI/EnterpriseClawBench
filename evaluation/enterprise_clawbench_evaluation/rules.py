from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from .artifacts import artifact_files, artifact_type, files_by_type


ERROR_TRACEBACK_RE = re.compile(r"Traceback \(most recent call last\)|\bException:|\bError:", re.I)
PLACEHOLDER_RE = re.compile(r"\bTODO\b|待补充|占位符|placeholder|\{\{[^}]+\}\}|\[[A-Z_]+_HERE\]", re.I)


def rule_rows(task: dict[str, Any]) -> list[dict[str, Any]]:
    evaluation = task.get("evaluation") if isinstance(task.get("evaluation"), dict) else {}
    rows = evaluation.get("rule_based") or task.get("rule_based") or []
    return [r for r in rows if isinstance(r, dict)]


def score_rules(task: dict[str, Any], case_dir: Path) -> dict[str, Any]:
    response = ""
    response_path = case_dir / "response.txt"
    if response_path.exists():
        response = response_path.read_text(encoding="utf-8", errors="replace")
    artifacts = artifact_files(case_dir / "artifacts", limit=10000)
    by_type = files_by_type(artifacts)

    results = []
    for rule in rule_rows(task):
        kind = str(rule.get("kind") or "")
        passed = True
        detail = ""
        if kind == "min_length":
            need = int(rule.get("chars") or 0)
            passed = len(response) >= need
            detail = f"response_chars={len(response)} required={need}"
        elif kind == "no_error_traceback":
            passed = ERROR_TRACEBACK_RE.search(response) is None
        elif kind == "no_unresolved_placeholder":
            passed = PLACEHOLDER_RE.search(response) is None
        elif kind == "artifact_count_by_type":
            typ = str(rule.get("type") or "")
            need = int(rule.get("min") or 1)
            count = len(by_type.get(typ, []))
            passed = count >= need
            detail = f"{typ}_count={count} required={need}"
        elif kind == "artifact_min_size_by_type":
            typ = str(rule.get("type") or "")
            need = int(rule.get("bytes") or 1)
            sizes = [p.stat().st_size for p in by_type.get(typ, []) if p.exists()]
            passed = bool(sizes) and max(sizes) >= need
            detail = f"{typ}_max_bytes={max(sizes) if sizes else 0} required={need}"
        elif kind == "html_valid_by_type":
            min_body = int(rule.get("min_body_chars") or 0)
            html_files = by_type.get("html", [])
            passed = any(_html_body_chars(p) >= min_body for p in html_files)
            detail = f"html_files={len(html_files)} required_min_body_chars={min_body}"
        else:
            passed = True
            detail = "unsupported_rule_kind_ignored"
        results.append({"kind": kind, "passed": bool(passed), "detail": detail, "rule": rule})

    passed_n = sum(1 for item in results if item["passed"])
    return {
        "passed": passed_n,
        "total": len(results),
        "pass_rate": (passed_n / len(results)) if results else None,
        "items": results,
        "artifact_count": len(artifacts),
        "artifact_types": {typ: len(paths) for typ, paths in sorted(by_type.items())},
    }


def required_artifact_missing(task: dict[str, Any], case_dir: Path) -> bool:
    artifacts = artifact_files(case_dir / "artifacts", limit=10000)
    if not _requires_file_output(task):
        return False
    return not artifacts


def _requires_file_output(task: dict[str, Any]) -> bool:
    runtime_contract = task.get("runtime_contract") if isinstance(task.get("runtime_contract"), dict) else {}
    if runtime_contract.get("requires_file_output") is True:
        return True
    return any(str(rule.get("kind") or "").startswith("artifact_") for rule in rule_rows(task))


def _html_body_chars(path: Path) -> int:
    text = path.read_text(encoding="utf-8", errors="replace")
    text = re.sub(r"<(script|style)\b[^>]*>.*?</\1>", " ", text, flags=re.I | re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    return len(re.sub(r"\s+", "", text))
