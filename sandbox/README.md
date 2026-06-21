# EnterpriseClawBench Sandbox

This module runs construction-produced `eval_tasks.jsonl` rows in open-sandbox
and writes an evaluation-compatible run directory.

Expected output protocol:

```text
run_dir/<task_id>/
  task.json
  prompt.txt
  response.txt
  raw_api_response.json
  result.json
  token_usage.json
  history.jsonl             # if open-sandbox exposes it
  artifacts/
```

Example:

```bash
PYTHONPATH=/path/to/EnterpriseClawBench \
python -m sandbox.cli run \
  --tasks construction_runs/public_session_full_000000000000000000/15_export/eval_tasks.from_task_pack.jsonl \
  --agent deepagents \
  --model claude-sonnet-4-6 \
  --workers 4
```

Omit `--out-dir` to create a fresh timestamped run under `evaluation_runs/`.
Provide `--out-dir` to resume that directory; completed cases are skipped and
failed/incomplete cases are rerun.

Then score the run with:

```bash
PYTHONPATH=/path/to/EnterpriseClawBench/evaluation \
python -m enterprise_clawbench_evaluation.cli judge-run \
  --tasks construction_runs/public_session_full_000000000000000000/15_export/eval_tasks.from_task_pack.jsonl \
  --run-dir evaluation_runs/public_session_deepagents_sonnet \
  --out-dir evaluation_runs/public_session_deepagents_sonnet_judged
```
