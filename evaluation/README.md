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

`judge-run` is resumable by default. It skips a case when the sandbox run case
directory already contains `enterprise_clawbench_judge_result.json`; pass
`--force` to recompute.
