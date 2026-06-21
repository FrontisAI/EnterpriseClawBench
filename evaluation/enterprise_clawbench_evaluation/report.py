from __future__ import annotations

from pathlib import Path
from statistics import mean
from typing import Any

from .io_utils import write_json


def choose_main_score(
    *,
    visual_required: bool,
    text_judge: dict[str, Any] | None,
    visual_judge: dict[str, Any] | None,
) -> dict[str, Any]:
    if visual_required:
        if not isinstance(visual_judge, dict):
            return {
                "main_score": None,
                "main_formal_score": None,
                "main_score_route": "visual",
                "main_score_error": "visual_judge_missing",
            }
        return {
            "main_score": visual_judge.get("semantic_score"),
            "main_formal_score": visual_judge.get("formal_score"),
            "main_score_route": "visual",
            "main_score_error": visual_judge.get("parse_error"),
        }
    if not isinstance(text_judge, dict):
        return {
            "main_score": None,
            "main_formal_score": None,
            "main_score_route": "text",
            "main_score_error": "text_judge_missing",
        }
    return {
        "main_score": text_judge.get("semantic_score"),
        "main_formal_score": text_judge.get("formal_score"),
        "main_score_route": "text",
        "main_score_error": text_judge.get("parse_error"),
    }


def summarize_results(rows: list[dict[str, Any]]) -> dict[str, Any]:
    main = [_num(row.get("main_score")) for row in rows]
    formal = [_num(row.get("main_formal_score")) for row in rows]
    text = [_num((row.get("text_judge") or {}).get("semantic_score")) for row in rows]
    visual_rows = [row for row in rows if row.get("visual_required")]
    visual = [_num((row.get("visual_judge") or {}).get("semantic_score")) for row in visual_rows]
    return {
        "case_count": len(rows),
        "main_n": sum(v is not None for v in main),
        "main_avg": _avg(main),
        "main_formal_avg": _avg(formal),
        "all_text_n": sum(v is not None for v in text),
        "all_text_avg": _avg(text),
        "visual_required_n": len(visual_rows),
        "visual_valid_n": sum(v is not None for v in visual),
        "visual_avg": _avg(visual),
        "main_error_counts": _counts(str(row.get("main_score_error") or "none") for row in rows),
    }


def write_summary(out_dir: Path, rows: list[dict[str, Any]]) -> None:
    summary = summarize_results(rows)
    write_json(out_dir / "judge_summary.json", summary)
    lines = [
        "# EnterpriseClawBench Evaluation Report",
        "",
        f"- cases: {summary['case_count']}",
        f"- main valid: {summary['main_n']}",
        f"- main avg: {_fmt(summary['main_avg'])}",
        f"- main formal avg: {_fmt(summary['main_formal_avg'])}",
        f"- all-text avg: {_fmt(summary['all_text_avg'])}",
        f"- visual valid: {summary['visual_valid_n']} / {summary['visual_required_n']}",
        "",
        "## Main score errors",
        "",
    ]
    for key, value in sorted(summary["main_error_counts"].items()):
        lines.append(f"- {key}: {value}")
    (out_dir / "REPORT_EVALUATION.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def _num(value: Any) -> float | None:
    try:
        return float(value)
    except Exception:
        return None


def _avg(values: list[float | None]) -> float | None:
    clean = [v for v in values if v is not None]
    return mean(clean) if clean else None


def _counts(values: Any) -> dict[str, int]:
    out: dict[str, int] = {}
    for value in values:
        out[value] = out.get(value, 0) + 1
    return out


def _fmt(value: Any) -> str:
    return "-" if value is None else f"{float(value):.3f}"
