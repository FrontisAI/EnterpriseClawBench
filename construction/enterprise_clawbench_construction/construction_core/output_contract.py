from __future__ import annotations

import re
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List


TYPE_LABELS = {
    "html": "HTML 页面",
    "markdown": "Markdown 文档",
    "spreadsheet": "表格文件",
    "presentation": "演示文稿",
    "code": "代码文件",
    "json": "JSON 文件",
    "image": "图片文件",
    "file": "文件",
}


OUTPUT_CONTRACT_HEADER = "## 交付要求"


def output_type_label(kind: str) -> str:
    return TYPE_LABELS.get(str(kind or "file").lower(), "文件")


def output_basename(output: Dict[str, Any]) -> str:
    return Path(str(output.get("path") or "")).name


def output_requires_exact_name(output: Dict[str, Any], prompt_text: str) -> bool:
    if output.get("public_name_required") is True:
        return True
    basename = output_basename(output)
    if not basename:
        return False
    text = str(prompt_text or "")
    return basename in text or str(output.get("path") or "") in text


def public_output_contract(outputs: List[Dict[str, Any]], prompt_text: str = "") -> str:
    if not outputs:
        return ""
    lines = [OUTPUT_CONTRACT_HEADER, "请把最终交付物写入 `/root/outputs/`。"]
    exact_items: List[str] = []
    loose_counts: Counter[str] = Counter()
    for item in outputs:
        kind = str(item.get("type") or "file").lower()
        if output_requires_exact_name(item, prompt_text):
            exact_items.append(f"- 生成 `{output_basename(item)}`（{output_type_label(kind)}）。")
        else:
            loose_counts[kind] += 1
    if loose_counts:
        for kind, count in sorted(loose_counts.items()):
            lines.append(f"- 生成 {count} 个 {output_type_label(kind)}；文件名可自定，但需与任务内容相关。")
    lines.extend(exact_items)
    lines.append("完成后在回复中简短说明产物路径。")
    return "\n".join(lines)


def normalize_prompt_format(text: str) -> str:
    text = str(text or "").replace("\r\n", "\n").replace("\r", "\n")
    lines = [line.rstrip() for line in text.split("\n")]
    text = "\n".join(lines).strip()
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"(\d+)\s*个(HTML|Markdown|JSON)", r"\1 个 \2", text)
    return text


def append_public_output_contract(prompt_text: str, outputs: List[Dict[str, Any]]) -> str:
    prompt_text = normalize_prompt_format(prompt_text)
    if not outputs:
        return prompt_text
    if OUTPUT_CONTRACT_HEADER in prompt_text:
        return prompt_text
    contract = public_output_contract(outputs, prompt_text)
    if not contract:
        return prompt_text
    return f"{prompt_text}\n\n{contract}".strip()


def valid_output_path(path: str) -> bool:
    raw = str(path or "").strip()
    if not raw:
        return False
    rel = raw.lstrip("/")
    if not rel.startswith("outputs/"):
        return False
    name = Path(rel).name
    if not name or name in {".", ".."}:
        return False
    if any(token in rel for token in ("\n", "\r", "\t", "。", "，", "；", "：")):
        return False
    if not Path(name).suffix and re.search(r"\s", rel):
        return False
    return True
