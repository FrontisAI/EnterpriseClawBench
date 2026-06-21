from __future__ import annotations

from pathlib import Path
from typing import Iterable

TEXT_JUDGE_SUFFIXES = {
    ".txt", ".md", ".markdown", ".json", ".jsonl",
    ".py", ".js", ".ts", ".tsx", ".jsx", ".sh", ".bash", ".zsh",
    ".css", ".scss", ".sql", ".yaml", ".yml", ".toml", ".ini",
    ".csv", ".tsv",
}

VISUAL_JUDGE_SUFFIXES = {
    ".html", ".htm",
    ".pdf",
    ".pptx", ".ppt",
    ".docx", ".doc",
    ".xlsx", ".xls",
    ".png", ".jpg", ".jpeg", ".webp", ".svg",
}

JUDGE_ALLOWED_SUFFIXES = TEXT_JUDGE_SUFFIXES | VISUAL_JUDGE_SUFFIXES

JUDGE_EXCLUDED_PATH_PARTS = {
    "ocr",
    "verify_temp",
    "__pycache__",
    "__macosx",
    "venv",
    ".venv",
    "site-packages",
}

JUDGE_EXCLUDED_NAME_PREFIXES = ("._", "crop", "gray_", "autoc_")
JUDGE_EXCLUDED_NAME_SUFFIXES = ("_tsv.tsv",)
JUDGE_EXCLUDED_NAMES = {".ds_store", "thumbs.db", "desktop.ini"}

TYPE_BY_SUFFIX = {
    ".md": "markdown",
    ".markdown": "markdown",
    ".html": "html",
    ".htm": "html",
    ".json": "json",
    ".jsonl": "json",
    ".py": "code",
    ".js": "code",
    ".ts": "code",
    ".tsx": "code",
    ".jsx": "code",
    ".sh": "code",
    ".css": "code",
    ".csv": "spreadsheet",
    ".tsv": "spreadsheet",
    ".xls": "spreadsheet",
    ".xlsx": "spreadsheet",
    ".ppt": "presentation",
    ".pptx": "presentation",
    ".doc": "document",
    ".docx": "document",
    ".pdf": "pdf",
    ".png": "image",
    ".jpg": "image",
    ".jpeg": "image",
    ".webp": "image",
    ".svg": "image",
}


def artifact_type(path: Path) -> str:
    return TYPE_BY_SUFFIX.get(path.suffix.lower(), "file")


def should_exclude_judge_artifact(path: Path, artifacts_dir: Path | None = None) -> bool:
    rel = path
    if artifacts_dir is not None:
        try:
            rel = path.relative_to(artifacts_dir)
        except ValueError:
            rel = path
    parts = {part.lower() for part in rel.parts}
    if parts & JUDGE_EXCLUDED_PATH_PARTS:
        return True
    name = path.name.lower()
    if name in JUDGE_EXCLUDED_NAMES:
        return True
    if name.startswith(JUDGE_EXCLUDED_NAME_PREFIXES):
        return True
    if name.endswith(JUDGE_EXCLUDED_NAME_SUFFIXES):
        return True
    return path.suffix.lower() not in JUDGE_ALLOWED_SUFFIXES


def artifact_files(artifacts_dir: Path, limit: int = 1000) -> list[Path]:
    if not artifacts_dir.exists():
        return []
    files = [
        p for p in artifacts_dir.rglob("*")
        if p.is_file() and not should_exclude_judge_artifact(p, artifacts_dir)
    ]
    return sorted(files)[:limit]


def route_for_artifacts(paths: Iterable[Path]) -> str:
    return "visual" if any(p.suffix.lower() in VISUAL_JUDGE_SUFFIXES for p in paths) else "text"


def files_by_type(paths: Iterable[Path]) -> dict[str, list[Path]]:
    out: dict[str, list[Path]] = {}
    for path in paths:
        out.setdefault(artifact_type(path), []).append(path)
    return out
