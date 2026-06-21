# Release Reproduction Guide

This guide describes the supported public workflow for the release version of
EnterpriseClawBench.

## What Is Reproducible

The repository ships one sanitized raw session:

```text
raw_session_example/000000000000000000/
```

External users can use the construction pipeline to turn this raw session into
a small benchmark task pack. They then run those tasks with their own agent or
sandbox and save outputs in the documented run protocol. The evaluation module
can score those outputs with rule checks and LLM judges.

The `sandbox/` wrapper is not the primary public reproduction path. It depends
on an open-sandbox SDK and server deployment that may not be available to all
users. The stable contract is the file protocol between construction, agent
execution, and evaluation.

## Step 1: Run Construction

Start from the cloned repository root:

```bash
git clone git@github.com:leo0302git/ecb.git
cd ecb
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
python -m pip install -e './[render]'
python -m playwright install chromium
```

The installed commands work from any directory. Verify construction:

```bash
enterprise-clawbench-construction list-stages
python -m unittest discover -s construction/tests -t construction -v
```

Run the offline mechanical smoke test:

```bash
enterprise-clawbench-construction run \
  --config construction/configs/smoke_raw_examples.yaml \
  --force \
  --to-stage 04_mechanical_join
```

Run the full public-session construction with an OpenAI-compatible API key:

```bash
export DMX_API_KEY='<your api key>'
enterprise-clawbench-construction run \
  --config construction/configs/public_session_full.yaml \
  --force
```

The final task pack is written to:

```text
../construction_runs/public_session_full_000000000000000000/13_pack_writer/enterprise_clawbench_public_session/
```

The runtime JSONL view is written to:

```text
../construction_runs/public_session_full_000000000000000000/15_export/eval_tasks.from_task_pack.jsonl
```

Each JSONL row includes:

- `task_id`
- `agent_prompt`
- `fixtures`
- `evaluation.rule_based`
- `semantic_rubric`
- role/function taxonomy fields such as `role_class`
- skill-subclass fields such as `skill_subclass` and `skill_route_summary`

## Step 2: Run The Tasks With Any Agent

For each task row, send `agent_prompt` to your agent. If `fixtures` are present,
make the referenced files available to the agent and tell it where they are.

Write outputs to this layout:

```text
evaluation_runs/<run_name>/<task_id>/
  task.json
  prompt.txt
  response.txt
  artifacts/
  result.json
  token_usage.json
  history.jsonl
```

Required files:

- `response.txt`
- `artifacts/`

Recommended files:

- `task.json`: exact task row used for the run
- `prompt.txt`: exact runtime prompt sent to the agent
- `result.json`: status, model, runtime, and error metadata
- `token_usage.json`: token usage if available
- `history.jsonl`: tool/turn trace if available

For text-only tasks, `artifacts/` may be empty. For artifact tasks, place final
deliverables under `artifacts/`. Do not place caches, temporary screenshots, or
dependency trees there.

If you only want to test the evaluator, use the bundled reference run instead
of running an agent:

```text
example_runs/public_session_deepagents_sonnet/
```

It is a sanitized `deepagents` + `claude-sonnet-4-6` run over the public
session tasks. It contains prompt, response, artifacts, token usage, and history
for each task, but not the raw provider response.

## Step 3: Validate The Run Directory

```bash
enterprise-clawbench-eval --help
python -m unittest discover -s evaluation/tests -t evaluation -v
enterprise-clawbench-eval validate-run \
  --tasks construction_runs/public_session_full_000000000000000000/15_export/eval_tasks.from_task_pack.jsonl \
  --run-dir example_runs/public_session_deepagents_sonnet
```

`issue_count` should be zero before judging.

## Step 4: Judge The Run

```bash
export DMX_API_KEY='<your api key>'
enterprise-clawbench-eval judge-run \
  --tasks construction_runs/public_session_full_000000000000000000/15_export/eval_tasks.from_task_pack.jsonl \
  --run-dir example_runs/public_session_deepagents_sonnet \
  --out-dir outputs/example_public_session_judge \
  --base-url https://www.dmxapi.cn/v1 \
  --text-judge-model claude-sonnet-4-6 \
  --visual-judge-model claude-sonnet-4-6
```

The evaluator writes:

```text
judge_results.jsonl
judge_summary.json
REPORT_EVALUATION.md
```

It also writes per-case judge evidence under each case directory.

## Judge Routing

The main score routing is strict:

- Text-only outputs use the text judge.
- Any visual artifact, including HTML, PDF, PPTX, DOCX, XLSX, image, or SVG,
  uses the visual judge.
- Visual cases never fall back to text as the main score.
- If visual evidence cannot be prepared, the error is recorded explicitly.

HTML and XLSX visual evidence is rendered with Playwright. PDF evidence uses
page screenshots. DOCX/PPTX evidence is converted to PDF before screenshotting
when LibreOffice is available.

## Failure Behavior

Construction stages that require LLM calls fail explicitly if the key, API, or
model call fails. They write `llm_error.json` in the stage directory. They do
not silently replace LLM stages with trivial placeholder logic.

Evaluation also records judge API failure or parse failure in the judge result
instead of fabricating a score.

## Expected Limitations

- The public raw session is intentionally small; it proves the protocol, not
  the full private benchmark scale.
- The sandbox wrapper may not run outside our open-sandbox deployment.
- Score values depend on the judge provider/model selected by the user.
