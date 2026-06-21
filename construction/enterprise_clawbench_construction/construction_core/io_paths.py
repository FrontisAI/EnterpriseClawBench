"""File IO path classification for EnterpriseClawBench construction.

Three categories of file paths show up in MetaAgent traces:

  1. user attachments      — from "附件: /root/inputs/..." in user message
  2. user-visible outputs  — /root/outputs/, outputs/   (final deliverables)
  3. internal artifacts    — .deepagents/, .codex/, .cache/, /tmp/, skills/SKILL.md
                             (agent scratch / memory / skill source — NOT deliverables)

We strictly separate them so:
  - Bench fixtures pull from user attachments
  - Bench expected_artifacts pull from user-visible outputs only
  - Internal artifacts are kept for audit but never enter eval
"""
from __future__ import annotations

import os
import re
from typing import List

# ---------- attachment parsing ----------

_ATTACH_LINE_RE = re.compile(r"附件\s*[:：]\s*(.+)")
# Path separators: Chinese commas/semicolons/quotes/parens. Whitespace is NOT a
# separator because Chinese filenames legitimately contain spaces.
_PATH_BREAK = re.compile(r"[,，;；、\"'`<>]")


def extract_attachments(text: str) -> List[str]:
    """Parse '附件: /root/inputs/X, /root/inputs/Y' style markers."""
    out: List[str] = []
    if not text:
        return out
    for line in text.splitlines():
        m = _ATTACH_LINE_RE.search(line)
        if not m:
            continue
        tail = m.group(1).strip()
        for part in _PATH_BREAK.split(tail):
            part = part.strip().rstrip("。.")
            if not part:
                continue
            if "/" in part or part.startswith("inputs/"):
                out.append(part)
    return _dedupe(out)


# Inline path references — match a path then stop at next path-break char OR
# certain whitespace patterns (newline, double space). Single internal space is OK.
_INLINE_INPUT_RE = re.compile(r"(?:/root)?/inputs/[^\n,，;；、\"'`<>)]+?(?=[,，;；、\"'`<>)\s]{2,}|[\n,，;；、\"'`<>)]|$)")
_INLINE_OUTPUT_RE = re.compile(r"(?:/root)?/outputs/[^\n,，;；、\"'`<>)]+?(?=[,，;；、\"'`<>)\s]{2,}|[\n,，;；、\"'`<>)]|$)")


def find_inline_input_paths(text: str) -> List[str]:
    if not text:
        return []
    return _dedupe(_INLINE_INPUT_RE.findall(text))


def find_inline_output_paths(text: str) -> List[str]:
    if not text:
        return []
    return _dedupe(_INLINE_OUTPUT_RE.findall(text))


# ---------- artifact classification ----------

_INTERNAL_MARKERS = (
    "/.deepagents/",
    "/.codex/",
    "/.claude/",
    "/agent/memory/",
    "/append_prompt/",
    "/.cache/",
    "/tmp/",
    "/memory_system/",   # observed in real data
    "/.frontis/",
)


def is_internal_artifact_path(path: str) -> bool:
    if not path:
        return False
    n = path.replace("\\", "/")
    if any(m in n for m in _INTERNAL_MARKERS):
        return True
    # Skill source files are internal scaffolding
    if n.endswith("/SKILL.md") and "/skills/" in n:
        return True
    return False


def is_user_visible_output_path(path: str) -> bool:
    if not path:
        return False
    n = path.replace("\\", "/")
    if is_internal_artifact_path(n):
        return False
    return (
        n.startswith("outputs/")
        or n.startswith("/root/outputs/")
        or "/outputs/" in n
    )


def split_artifacts(paths: List[str]):
    """Return (user_visible, internal) preserving order."""
    user_visible: List[str] = []
    internal: List[str] = []
    seen_uv: set = set()
    seen_in: set = set()
    for p in paths:
        if not p:
            continue
        if is_internal_artifact_path(p):
            if p not in seen_in:
                internal.append(p); seen_in.add(p)
        elif is_user_visible_output_path(p) or _looks_like_user_path(p):
            if p not in seen_uv:
                user_visible.append(p); seen_uv.add(p)
        # other paths (relative, ambiguous) → drop silently
    return user_visible, internal


def _looks_like_user_path(p: str) -> bool:
    """Heuristic: a path with a recognizable user-doc extension and not internal."""
    n = p.lower()
    return any(n.endswith(ext) for ext in (
        ".md", ".html", ".htm", ".pdf", ".docx", ".pptx", ".xlsx",
        ".csv", ".tsv", ".json", ".yaml", ".yml", ".jpg", ".jpeg",
        ".png", ".svg", ".js", ".py", ".sh",
    )) and not is_internal_artifact_path(p)


# ---------- workspace path mapping (for bench fixtures) ----------

def safe_basename(path: str) -> str:
    if not path:
        return ""
    n = path.replace("\\", "/").rstrip("/")
    return n.split("/")[-1]


def workspace_input_path(source_path: str, idx: int = 1) -> str:
    name = safe_basename(source_path) or f"input_{idx:03d}.dat"
    return f"inputs/{name}"


def workspace_output_path(source_path: str, idx: int = 1, fallback_type: str = None) -> str:
    name = safe_basename(source_path)
    if not name:
        ext = default_extension(fallback_type)
        name = f"result_{idx:03d}.{ext}"
    return f"outputs/{name}"


_EXT_BY_TYPE = {
    "html": "html",
    "markdown": "md",
    "spreadsheet": "xlsx",
    "presentation": "pptx",
    "code": "py",
    "json": "json",
    "email": "md",
    "file": "txt",
    "image": "png",
}


def default_extension(output_artifact_type) -> str:
    return _EXT_BY_TYPE.get(str(output_artifact_type or "").lower(), "md")


def infer_file_type(path: str, fallback: str = None) -> str:
    if not path:
        return fallback or "unknown"
    ext = os.path.splitext(path)[1].lower().lstrip(".")
    by_ext = {
        "html": "html", "htm": "html",
        "md": "markdown",
        "xlsx": "spreadsheet", "csv": "spreadsheet", "tsv": "spreadsheet",
        "pptx": "presentation",
        "py": "code", "js": "code", "ts": "code", "sh": "code",
        "json": "json",
        "pdf": "file", "docx": "file",
        "png": "image", "jpg": "image", "jpeg": "image", "svg": "image",
    }
    return by_ext.get(ext, fallback or "file")


# ---------- helpers ----------

def _dedupe(xs):
    seen = set()
    out = []
    for x in xs:
        if x not in seen:
            seen.add(x); out.append(x)
    return out
