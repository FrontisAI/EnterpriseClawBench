from __future__ import annotations

import datetime as dt
import json
import time
from pathlib import Path
from typing import Any

from .io_utils import maybe_hash, write_json


def now_iso() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


class StageRecorder:
    def __init__(self, run_dir: Path, stage_name: str, cfg: dict[str, Any], *, force: bool = False) -> None:
        self.run_dir = run_dir
        self.stage_name = stage_name
        self.cfg = cfg
        self.force = force
        self.stage_dir = run_dir / stage_name
        self.manifest_path = self.stage_dir / "_stage_manifest.json"
        self.started = time.time()
        self.started_at = now_iso()
        self.inputs: list[dict[str, Any]] = []
        self.outputs: list[dict[str, Any]] = []

    def __enter__(self) -> "StageRecorder":
        self.stage_dir.mkdir(parents=True, exist_ok=True)
        if self.manifest_path.exists() and not self.force:
            previous = json.loads(self.manifest_path.read_text(encoding="utf-8"))
            if previous.get("status") == "completed":
                raise FileExistsError(f"stage already completed; use --force to rerun: {self.stage_name}")
        write_json(
            self.manifest_path,
            {
                "stage": self.stage_name,
                "status": "running",
                "started_at": self.started_at,
                "config_path": self.cfg.get("_config_path"),
            },
        )
        return self

    def add_input(self, path: Path) -> None:
        self.inputs.append(maybe_hash(path))

    def add_output(self, path: Path) -> None:
        self.outputs.append(maybe_hash(path))

    def complete(self, summary: dict[str, Any] | None = None) -> dict[str, Any]:
        payload = {
            "stage": self.stage_name,
            "status": "completed",
            "started_at": self.started_at,
            "completed_at": now_iso(),
            "elapsed_sec": round(time.time() - self.started, 3),
            "config_path": self.cfg.get("_config_path"),
            "inputs": self.inputs,
            "outputs": self.outputs,
            "summary": summary or {},
        }
        write_json(self.manifest_path, payload)
        return payload

    def fail(self, exc: BaseException) -> None:
        write_json(
            self.manifest_path,
            {
                "stage": self.stage_name,
                "status": "failed",
                "failed_at": now_iso(),
                "elapsed_sec": round(time.time() - self.started, 3),
                "error": f"{type(exc).__name__}: {exc}",
                "config_path": self.cfg.get("_config_path"),
                "inputs": self.inputs,
                "outputs": self.outputs,
            },
        )

    def __exit__(self, exc_type: Any, exc: BaseException | None, tb: Any) -> bool:
        if exc is not None:
            self.fail(exc)
        return False
