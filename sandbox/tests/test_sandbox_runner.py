from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path
from unittest.mock import patch

from sandbox.cli import build_parser, cmd_run
from sandbox.open_sandbox_client import chat_extra_fields
from sandbox.runner import run_case, run_tasks
from sandbox.task_io import build_prompt, fixture_uploads, write_jsonl


class FakeResult:
    def __init__(self, size: int = 0) -> None:
        self.size = size


class FakeNode:
    def __init__(self, path: str, type: str = "file") -> None:
        self.path = path
        self.type = type


class FakeReply:
    text = "done\n__FINAL__: final answer\n__USAGE__:{}"
    stdout = None
    stderr = None
    exit_code = 0
    model = "sonnet-4.6"
    session_id = "session-1"
    turn_id = "turn-1"
    source = "deepagents"
    messages = [{"role": "assistant", "model": "sonnet-4.6", "usage": {"input_tokens": 10, "output_tokens": 5}}]


class FakeSandboxChat:
    def __init__(self, **kwargs) -> None:
        self.kwargs = kwargs
        self.sandbox_id = "sandbox-1"
        self.uploads = []
        self.killed = False

    def upload(self, local_path: str, remote_path: str) -> FakeResult:
        self.uploads.append((local_path, remote_path))
        return FakeResult(Path(local_path).stat().st_size)

    def chat(self, prompt: str, **kwargs) -> FakeReply:
        self.prompt = prompt
        self.chat_kwargs = kwargs
        return FakeReply()

    def list_files(self, remote_root: str, max_depth: int = 6):
        return [FakeNode(remote_root.rstrip("/") + "/report.md")]

    def download(self, remote_path: str, local_path: str) -> FakeResult:
        target = Path(local_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        if remote_path.endswith("history.jsonl"):
            target.write_text(json.dumps({"usage": {"input_tokens": 12, "output_tokens": 6}}, ensure_ascii=False) + "\n", encoding="utf-8")
        else:
            target.write_text("# report\n", encoding="utf-8")
        return FakeResult(target.stat().st_size)

    def kill(self) -> bool:
        self.killed = True
        return True

    def close(self) -> None:
        return None


class SandboxRunnerTests(unittest.TestCase):
    def test_prompt_and_fixture_upload_contract(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            fixture = Path(tmp) / "input.png"
            fixture.write_bytes(b"png")
            row = {
                "task_id": "task-1",
                "agent_prompt": "make a report",
                "fixtures": [{"local_source_path": str(fixture), "target_path": "inputs/input.png"}],
                "runtime_contract": {"requires_file_output": True},
            }
            uploads, missing = fixture_uploads(row)
            prompt = build_prompt(row, uploads)

        self.assertEqual(missing, [])
        self.assertEqual(uploads[0]["remote_path"], "/workspace/inputs/task-1/input.png")
        self.assertIn("/workspace/outputs/task-1", prompt)
        self.assertIn("requires file artifacts", prompt)

    def test_kimi_deepagents_disables_thinking(self) -> None:
        fields = chat_extra_fields("deepagents", "kimi-k2.6", ["/workspace/inputs/task/a.png"])
        self.assertEqual(fields["extra_body"]["thinking"]["type"], "disabled")
        self.assertEqual(fields["images"], ["/workspace/inputs/task/a.png"])

    def test_run_case_writes_evaluation_protocol(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fixture = root / "input.txt"
            fixture.write_text("input", encoding="utf-8")
            row = {
                "task_id": "task-1",
                "agent_prompt": "write a report",
                "fixtures": [{"local_source_path": str(fixture), "target_path": "inputs/input.txt"}],
            }
            args = Namespace(
                out_dir=str(root / "run"),
                clean_failed=True,
                skip_existing=True,
                agent="deepagents",
                model="sonnet-4.6",
                base_url=None,
                sandbox_api_key_env=None,
                timeout=60.0,
                chat_timeout=60.0,
                memory=None,
                cpu=None,
                download_max_depth=4,
                download_history=True,
                kill_sandbox=True,
            )

            result = run_case(row, args, chat_cls=FakeSandboxChat)
            case_dir = root / "run" / "task-1"

            self.assertEqual(result["status"], "completed")
            self.assertTrue((case_dir / "response.txt").is_file())
            self.assertTrue((case_dir / "artifacts" / "report.md").is_file())
            self.assertTrue((case_dir / "history.jsonl").is_file())
            self.assertEqual(json.loads((case_dir / "token_usage.json").read_text())["totals"]["input_tokens"], 12)

    def test_run_tasks_dry_run(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            tasks = root / "tasks.jsonl"
            write_jsonl(tasks, [{"task_id": "task-1", "agent_prompt": "x"}])
            args = Namespace(
                tasks=str(tasks),
                out_dir=str(root / "run"),
                agent="deepagents",
                model="sonnet-4.6",
                workers=2,
                limit=None,
                dry_run=True,
                append_results=False,
            )
            summary = run_tasks(args, chat_cls=FakeSandboxChat)
            self.assertEqual(summary["planned"], 1)
            self.assertTrue((root / "run" / "sandbox_plan.json").is_file())

    def test_cli_without_out_dir_creates_timestamped_run(self) -> None:
        args = build_parser().parse_args([
            "run",
            "--tasks", "tasks.jsonl",
            "--agent", "deepagents",
            "--model", "claude-sonnet-4-6",
            "--dry-run",
        ])
        with patch("sandbox.cli.time.strftime", return_value="20260621_120000"), \
             patch("sandbox.cli.run_tasks", return_value={"status": "dry_run"}) as run_tasks_mock:
            rc = cmd_run(args)

        self.assertEqual(rc, 0)
        self.assertEqual(
            run_tasks_mock.call_args.args[0].out_dir,
            "evaluation_runs/sandbox_deepagents_claude-sonnet-4-6_20260621_120000",
        )


if __name__ == "__main__":
    unittest.main()
