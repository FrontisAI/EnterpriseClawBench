# Public Session Example Run

This is a sanitized reference run for the tasks generated from:

```text
raw_session_example/000000000000000000/
```

Run metadata:

- agent: `deepagents`
- model: `claude-sonnet-4-6`
- task count: 3
- status: all completed
- includes one image-fixture task and two HTML artifact tasks

The original raw API response is intentionally not included. The tracked files
are enough for evaluation and audit:

```text
<task_id>/
  task.json
  prompt.txt
  response.txt
  result.json
  token_usage.json
  history.jsonl
  artifacts/
```

To validate this example after running construction:

```bash
cd evaluation
python -m enterprise_clawbench_evaluation.cli validate-run \
  --tasks ../construction_runs/public_session_full_000000000000000000/15_export/eval_tasks.from_task_pack.jsonl \
  --run-dir ../example_runs/public_session_deepagents_sonnet
```

To judge it:

```bash
cd evaluation
export DMX_API_KEY='<your api key>'
python -m enterprise_clawbench_evaluation.cli judge-run \
  --tasks ../construction_runs/public_session_full_000000000000000000/15_export/eval_tasks.from_task_pack.jsonl \
  --run-dir ../example_runs/public_session_deepagents_sonnet \
  --out-dir ../outputs/example_public_session_judge \
  --base-url https://www.dmxapi.cn/v1 \
  --text-judge-model claude-sonnet-4-6 \
  --visual-judge-model claude-sonnet-4-6
```
