"""Shared helpers: paths, IO, logging."""
from __future__ import annotations

import json
import logging
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, Iterator, List, Optional

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
SKILLS_DIR = PROJECT_ROOT / "skills"
TASKS_DIR = PROJECT_ROOT / "tasks"

# raw/ default search order (first match wins):
#   $RAW_DIR
#   <construction>/raw
#   <repo>/raw
def _default_raw_dir() -> Path:
    env = os.environ.get("RAW_DIR")
    if env:
        return Path(env)
    for cand in [
        PROJECT_ROOT / "raw",
        PROJECT_ROOT.parent / "raw",
    ]:
        if cand.exists():
            return cand.resolve()
    return (PROJECT_ROOT.parent / "raw").resolve()


DEFAULT_RAW_DIR = _default_raw_dir()


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        h = logging.StreamHandler(sys.stderr)
        h.setFormatter(logging.Formatter("[%(asctime)s] %(levelname)s %(name)s: %(message)s",
                                         datefmt="%H:%M:%S"))
        logger.addHandler(h)
        logger.setLevel(logging.INFO)
    return logger


def iter_raw_traces(raw_dir: Path = DEFAULT_RAW_DIR) -> Iterator[Path]:
    if not raw_dir.exists():
        raise FileNotFoundError(f"raw dir not found: {raw_dir}")
    yield from sorted(raw_dir.glob("*.json"))


def load_trace(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def write_jsonl(records: Iterable[Dict[str, Any]], path: Path) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with path.open("w", encoding="utf-8") as f:
        for rec in records:
            f.write(json.dumps(rec, ensure_ascii=False, default=_json_default))
            f.write("\n")
            n += 1
    return n


def read_jsonl(path: Path) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def _json_default(o: Any):
    if isinstance(o, datetime):
        return o.isoformat()
    if isinstance(o, set):
        return sorted(o)
    raise TypeError(f"not serialisable: {type(o)}")


# ---------- timestamp parsing ----------

# common forms in this dataset:
#   "2026-03-23 10:47:45"   (assumed CST per leading user-text marker)
#   "2026-03-23T10:48:16.993930"
_TS_NAIVE = re.compile(r"^\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}:\d{2}")


def parse_ts(s: Optional[str]) -> Optional[datetime]:
    if not s:
        return None
    s = s.strip()
    # try ISO first
    try:
        return datetime.fromisoformat(s)
    except Exception:
        pass
    if _TS_NAIVE.match(s):
        try:
            return datetime.strptime(s[:19], "%Y-%m-%d %H:%M:%S")
        except Exception:
            try:
                return datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S")
            except Exception:
                return None
    return None


# strip leading "[2026-03-23 10:47:42 CST] " from user text
_USER_PREFIX = re.compile(r"^\[\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}:\d{2}(?:\s+[A-Z]{2,5})?\]\s*")


def strip_user_prefix(text: Optional[str]) -> str:
    if not text:
        return ""
    return _USER_PREFIX.sub("", text)


# ---------- typo / cleanup ----------

TOOL_NAME_FIXES = {
    "shellshell": "shell",
    "write_filewrite_file": "write_file",
}


def canonical_tool_name(name: Optional[str]) -> Optional[str]:
    if name is None:
        return None
    return TOOL_NAME_FIXES.get(name, name)
