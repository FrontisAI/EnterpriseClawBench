from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SMOKE_ROOT = Path("/tmp/enterprise_clawbench_construction_smoke")


def write_smoke_input() -> None:
    if SMOKE_ROOT.exists():
        shutil.rmtree(SMOKE_ROOT)
    session = SMOKE_ROOT / "raw_sessions" / "s001"
    session.mkdir(parents=True)
    events = [
        {
            "version": 1,
            "type": "message",
            "role": "user",
            "content": "请根据下面记录整理一份会议纪要，包含结论和待办。记录：产品评审通过，A负责下周给出排期。",
            "ts": 1780280000.0,
        },
        {
            "version": 1,
            "type": "message",
            "role": "assistant",
            "content": "已整理会议纪要：结论为产品评审通过；待办为 A 下周给出排期。",
            "ts": 1780280010.0,
        },
    ]
    (session / "history.jsonl").write_text("\n".join(json.dumps(item, ensure_ascii=False) for item in events) + "\n", encoding="utf-8")


def test_offline_smoke_pipeline_runs_to_mechanical_join() -> None:
    write_smoke_input()
    env = dict(os.environ)
    env["PYTHONPATH"] = str(ROOT)
    cmd = [
        sys.executable,
        "-m",
        "enterprise_clawbench_construction.cli",
        "run",
        "--config",
        str(ROOT / "configs" / "smoke.yaml"),
        "--force",
        "--to-stage",
        "04_mechanical_join",
    ]
    subprocess.run(cmd, cwd=ROOT, env=env, check=True, text=True, capture_output=True)

    assert (SMOKE_ROOT / "00_inventory" / "session_inventory.jsonl").exists()
    assert (SMOKE_ROOT / "01_extract_turns" / "turn_units.jsonl").exists()
    assert (SMOKE_ROOT / "04_mechanical_join" / "mechanical_usable.jsonl").exists()
