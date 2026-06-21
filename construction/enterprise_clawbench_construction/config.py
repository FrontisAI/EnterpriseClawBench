from __future__ import annotations

import copy
import os
from pathlib import Path
from typing import Any

import yaml


DEFAULT_CONFIG: dict[str, Any] = {
    "run": {
        "run_dir": "construction_runs/default",
    },
    "input": {
        "raw_session_dir": "raw_session_example",
        "session_ids": None,
    },
    "turn_extraction": {
        "max_sessions": None,
    },
    "segmentation": {
        "use_llm": True,
        "model": "claude-haiku-4-5-20251001",
        "user_kind": "all",
    },
    "mechanical": {
        "min_user_chars": 10,
        "progress_every": 500,
        "network_workers": 32,
        "network_attempts": 3,
        "network_timeout": 8.0,
    },
    "llm": {
        "enabled": True,
        "api_key_env": "DMX_API_KEY",
        "base_url": "https://www.dmxapi.cn/v1",
        "self_contain_model": "claude-sonnet-4-6",
        "big_class_model": "claude-sonnet-4-6",
        "segmentation_model": "claude-haiku-4-5-20251001",
        "workers": 8,
        "max_attempts": 4,
        "timeout": 120.0,
        "limit": None,
    },
    "rules_rubrics": {
        "model": "claude-sonnet-4-6",
        "workers": 8,
        "timeout": 90.0,
        "max_attempts": 4,
        "allow_failures": False,
    },
    "semantic_rubric": {
        "model": "claude-sonnet-4-6",
        "workers": 8,
        "timeout": 120.0,
        "max_attempts": 4,
        "allow_failures": False,
        "dry_run": False,
    },
    "selection": {
        "max_tasks": None,
    },
    "pack": {
        "name": "enterprise_clawbench_auto",
    },
}


def deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    out = copy.deepcopy(base)
    for key, value in (override or {}).items():
        if isinstance(value, dict) and isinstance(out.get(key), dict):
            out[key] = deep_merge(out[key], value)
        else:
            out[key] = value
    return out


def load_config(path: Path) -> dict[str, Any]:
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) if path.exists() else {}
    cfg = deep_merge(DEFAULT_CONFIG, raw or {})
    cfg["_config_path"] = str(path.resolve())
    return cfg


def project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def repo_path(value: str | Path) -> Path:
    path = Path(os.path.expandvars(str(value))).expanduser()
    if path.is_absolute():
        return path.resolve()
    return (project_root() / path).resolve()


def run_dir(cfg: dict[str, Any]) -> Path:
    return repo_path(str(cfg["run"]["run_dir"]))


def raw_session_dir(cfg: dict[str, Any]) -> Path:
    return repo_path(str(cfg["input"].get("raw_session_dir") or "raw_session_example"))


def require_api_key(cfg: dict[str, Any]) -> str:
    env_name = str(cfg["llm"].get("api_key_env") or "DMX_API_KEY")
    value = os.environ.get(env_name)
    if not value:
        raise RuntimeError(f"{env_name} is required for LLM construction stages")
    return value
