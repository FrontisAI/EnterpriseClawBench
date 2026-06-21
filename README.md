# EnterpriseClawBench

EnterpriseClawBench contains three decoupled modules for enterprise agent
benchmarking:

- `construction/`: raw enterprise sessions to benchmark task packs.
- `sandbox/`: benchmark task packs to open-sandbox agent run directories.
- `evaluation/`: agent run directories to rule/judge scores and reports.

The construction package starts from raw enterprise session directories and
writes an auditable task pack:

```text
task/
  prompt.md
  metadata.json
  rules.json
  rubric.json
  fixture_manifest.json
  fixtures/
```

The sandbox package is intentionally separate from both construction and
evaluation. It only consumes construction-exported `eval_tasks.jsonl` rows and
writes the simple run protocol consumed by evaluation.

## Repository Layout

```text
construction/            # benchmark construction package
sandbox/                 # open-sandbox execution package
evaluation/              # artifact/rubric evaluation package
docs/                    # protocol notes
raw_session_example/     # one small public raw-session snapshot for smoke/full reproduction
```

Generated outputs are intentionally ignored:

```text
construction_runs/
evaluation_runs/
outputs/
```

## Construction Quickstart

```bash
cd construction
python -m unittest discover -s tests -v
python -m enterprise_clawbench_construction.cli list-stages
```

Offline smoke against the bundled public raw session:

```bash
cd construction
python -m enterprise_clawbench_construction.cli run \
  --config configs/smoke_raw_examples.yaml \
  --force \
  --to-stage 04_mechanical_join
```

Full construction from the bundled public raw session requires an
OpenAI-compatible API key:

```bash
cd construction
export DMX_API_KEY='...'
python -m enterprise_clawbench_construction.cli run \
  --config configs/public_session_full.yaml \
  --force
```

Without `--force`, construction resumes automatically: completed stages are
skipped and execution continues from the first incomplete stage. If a middle
stage is missing, downstream stages are recomputed so the final task pack is
consistent.

The full run writes its final task pack under:

```text
../construction_runs/public_session_full_000000000000000000/13_pack_writer/
```

It also writes an evaluation JSONL at:

```text
../construction_runs/public_session_full_000000000000000000/15_export/eval_tasks.from_task_pack.jsonl
```

## Sandbox Quickstart

Run the constructed tasks in open-sandbox and write an evaluation-compatible
run directory:

```bash
PYTHONPATH=/path/to/EnterpriseClawBench \
python -m sandbox.cli run \
  --tasks construction_runs/public_session_full_000000000000000000/15_export/eval_tasks.from_task_pack.jsonl \
  --agent deepagents \
  --model claude-sonnet-4-6 \
  --workers 4
```

If `--out-dir` is omitted, sandbox creates a new timestamped directory under
`evaluation_runs/`. If `--out-dir` is provided, sandbox resumes inside that
directory and skips cases whose `result.json` is already completed.

Each case is written as:

```text
evaluation_runs/<run_name>/<task_id>/
  task.json
  prompt.txt
  response.txt
  raw_api_response.json
  result.json
  token_usage.json
  history.jsonl
  artifacts/
```

## Evaluation Quickstart

```bash
cd evaluation
python -m unittest discover -s tests -v
```

Judge a sandbox run:

```bash
PYTHONPATH=/path/to/EnterpriseClawBench/evaluation \
python -m enterprise_clawbench_evaluation.cli judge-run \
  --tasks construction_runs/public_session_full_000000000000000000/15_export/eval_tasks.from_task_pack.jsonl \
  --run-dir evaluation_runs/public_session_deepagents_sonnet \
  --out-dir evaluation_runs/public_session_deepagents_sonnet_judged
```

Without `--force`, `judge-run` skips cases that already have
`enterprise_clawbench_judge_result.json` in the sandbox run directory. Add
`--force` to recompute judge results.

See [docs/evaluation_protocol.md](docs/evaluation_protocol.md) for expected
run layout and judge routing behavior.

## Notes

- Secrets are never stored in configs. Provide judge/construction keys through
  environment variables.
- The public repository tracks only one sanitized raw-session example:
  `raw_session_example/000000000000000000`.
- The construction pipeline is self-contained and does not import from the
  private FrontisBench workspace.
- The sandbox package is a thin local wrapper around the installed
  `sandbox_sdk`; generated run evidence stays under ignored `evaluation_runs/`.
