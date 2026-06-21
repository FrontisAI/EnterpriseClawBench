# EnterpriseClawBench Evaluation

This package scores externally produced agent runs. It does not run a sandbox.

Expected run protocol:

```text
runs/<run_name>/<task_id>/
  response.txt
  artifacts/
  task.json          # optional; task rows can also come from --tasks
  history.jsonl      # optional
  metadata.json      # optional
```

Main score routing is strict:

- Text-only outputs use the text judge.
- Any visual artifact (`.html`, `.pdf`, `.pptx`, `.docx`, `.xlsx`, image, `.svg`) must use the visual judge.
- If visual evidence or visual judge is unavailable, the main score is left blank and an explicit error is recorded. It never falls back to text.

Default evidence budget:

```text
--max-output-images 32
--max-output-pages 6
--max-output-text-chars 12000
```

`judge-run` is resumable by default. It skips a case when the agent-run case
directory already contains `enterprise_clawbench_judge_result.json`; pass
`--force` to recompute.

## Minimal external workflow

Construction exports:

```text
construction_runs/.../15_export/eval_tasks.from_task_pack.jsonl
```

Run each task with any agent or sandbox. Then create:

```text
evaluation_runs/<run_name>/<task_id>/
  response.txt
  artifacts/
  task.json          # recommended copy of the task row
```

For a ready-made example run, use:

```text
../example_runs/public_session_deepagents_sonnet/
```

Validate before judging:

```bash
python -m enterprise_clawbench_evaluation.cli validate-run \
  --tasks ../construction_runs/public_session_full_000000000000000000/15_export/eval_tasks.from_task_pack.jsonl \
  --run-dir ../example_runs/public_session_deepagents_sonnet
```

Judge with an OpenAI-compatible API key:

```bash
export DMX_API_KEY='<your api key>'
python -m enterprise_clawbench_evaluation.cli judge-run \
  --tasks ../construction_runs/public_session_full_000000000000000000/15_export/eval_tasks.from_task_pack.jsonl \
  --run-dir ../example_runs/public_session_deepagents_sonnet \
  --out-dir ../outputs/example_public_session_judge \
  --base-url https://www.dmxapi.cn/v1 \
  --text-judge-model claude-sonnet-4-6 \
  --visual-judge-model claude-sonnet-4-6
```
