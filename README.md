# EnterpriseClawBench

EnterpriseClawBench is a benchmark and evaluation protocol for coding-agent systems on realistic enterprise workflows. It focuses on complete agent systems, including both the harness and the model, and evaluates whether agents can operate in workspaces, understand files, use tools, and deliver usable business artifacts.

[Leaderboard](https://frontisai.github.io/EnterpriseClawBench/) · [Quickstart](#quickstart) · [Repository Layout](#repository-layout) · [Evaluation Protocol](docs/evaluation_protocol.md)

<p align="center">
  <img src="assets/figures/fig4_leaderboard/figure.png" alt="EnterpriseClawBench leaderboard" width="94%">
</p>

<p align="center">
  <a href="assets/figures/fig4_leaderboard/figure.pdf">Leaderboard PDF</a>
  ·
  <a href="https://frontisai.github.io/EnterpriseClawBench/">Interactive leaderboard</a>
</p>

## News

- EnterpriseClawBench public leaderboard is online.
- We release the benchmark construction and evaluation pipeline.
- We release a sanitized public session example and reference outputs for reproducing the evaluation workflow.

## Overview

Enterprise agents increasingly work inside persistent workspaces: they inspect uploaded files, call tools, create documents, update spreadsheets, generate web pages, and return multimodal deliverables. EnterpriseClawBench is designed for this setting.

The benchmark is built from real enterprise agent sessions through a privacy-preserving construction pipeline. Since the original sessions contain proprietary information, this repository releases:

- a sanitized public raw-session example;
- the benchmark construction pipeline;
- the local evaluation pipeline;
- the sandbox run-directory protocol;
- a small reference run for evaluation smoke tests;
- aggregate leaderboard data and public visualizations.

The full private benchmark data are not released.

## Key Results

### Main Leaderboard

The public leaderboard compares harness-model systems rather than base models alone. Each bar is one agent configuration.

<p align="center">
  <img src="assets/figures/fig4_leaderboard/figure.png" alt="Main leaderboard by harness-model combination" width="94%">
</p>

PDF: [assets/figures/fig4_leaderboard/figure.pdf](assets/figures/fig4_leaderboard/figure.pdf)

### Score-Cost Tradeoff

Enterprise agent quality is coupled with cost and runtime. The score-cost plot summarizes the deployment tradeoff across harness-model configurations.

<p align="center">
  <img src="assets/figures/fig9_score_cost/figure.png" alt="Score-cost tradeoff" width="94%">
</p>

PDF: [assets/figures/fig9_score_cost/figure.pdf](assets/figures/fig9_score_cost/figure.pdf)

### Benchmark Construction Pipeline

EnterpriseClawBench converts raw session traces into benchmark tasks through filtering, fixture recovery, self-contained rewriting, taxonomy assignment, rule generation, and rubric generation.

<p align="center">
  <img src="assets/figures/fig2_funnel/figure.png" alt="Benchmark construction funnel" width="76%">
</p>

PDF: [assets/figures/fig2_funnel/figure.pdf](assets/figures/fig2_funnel/figure.pdf)

### Task and Artifact Analysis

<table>
  <tr>
    <td width="50%">
      <img src="assets/figures/fig3_benchmark_statistics/figure.png" alt="Benchmark statistics">
      <br>
      <a href="assets/figures/fig3_benchmark_statistics/figure.pdf">Benchmark statistics PDF</a>
    </td>
    <td width="50%">
      <img src="assets/figures/fig6_artifact_type_heatmap/figure.png" alt="Artifact type heatmap">
      <br>
      <a href="assets/figures/fig6_artifact_type_heatmap/figure.pdf">Artifact heatmap PDF</a>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="assets/figures/fig5_role_class_heatmap/figure.png" alt="Role class heatmap">
      <br>
      <a href="assets/figures/fig5_role_class_heatmap/figure.pdf">Task class heatmap PDF</a>
    </td>
    <td width="50%">
      <img src="assets/figures/fig7_dimension_profile_heatmap/figure.png" alt="Dimension profile heatmap">
      <br>
      <a href="assets/figures/fig7_dimension_profile_heatmap/figure.pdf">Dimension profile PDF</a>
    </td>
  </tr>
</table>

<details>
<summary>More figures</summary>

### Pipeline Overview

<p align="center">
  <img src="assets/figures/fig1_pipeline/figure.png" alt="EnterpriseClawBench pipeline" width="94%">
</p>

PDF: [assets/figures/fig1_pipeline/figure.pdf](assets/figures/fig1_pipeline/figure.pdf)

### Skill Transfer

<p align="center">
  <img src="assets/figures/fig8_skill_transfer_heatmap/figure.png" alt="Skill transfer heatmap" width="78%">
</p>

PDF: [assets/figures/fig8_skill_transfer_heatmap/figure.pdf](assets/figures/fig8_skill_transfer_heatmap/figure.pdf)

### Judge Ablation

<p align="center">
  <img src="assets/figures/fig10_judge_ablation_heatmaps/figure.png" alt="Judge ablation heatmaps" width="78%">
</p>

PDF: [assets/figures/fig10_judge_ablation_heatmaps/figure.pdf](assets/figures/fig10_judge_ablation_heatmaps/figure.pdf)

</details>

## Repository Layout

```text
construction/            Benchmark construction package
sandbox/                 Agent sandbox execution package
evaluation/              Artifact and rubric evaluation package
docs/                    Setup, protocol, and reproduction notes
raw_session_example/     Sanitized public raw-session snapshot
example_runs/            Sanitized reference agent-run result
assets/figures/          Public figure PNG/PDF assets
```

Generated outputs are intentionally ignored:

```text
construction_runs/
evaluation_runs/
outputs/
```

## Quickstart

Install the public modules once from the cloned repository root:

```bash
git clone https://github.com/FrontisAI/EnterpriseClawBench
cd EnterpriseClawBench
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
python -m pip install -e './[render]'
python -m playwright install chromium
```

Verify the construction package:

```bash
enterprise-clawbench-construction list-stages
python -m unittest discover \
  -s construction/tests \
  -t construction \
  -v
```

Run an offline construction smoke test against the bundled public raw session:

```bash
cd construction
enterprise-clawbench-construction run \
  --config configs/smoke_raw_examples.yaml \
  --force \
  --to-stage 04_mechanical_join
```

Run the full construction pipeline from the bundled public raw session. LLM-backed stages require an OpenAI-compatible API key:

```bash
cd construction
export DMX_API_KEY='...'
enterprise-clawbench-construction run \
  --config configs/public_session_full.yaml \
  --force
```

Without `--force`, construction resumes automatically from the first incomplete stage.

## Agent Run Protocol

After construction, each row in `eval_tasks.from_task_pack.jsonl` is a task to run with an agent. Users may use any sandbox, agent harness, or manual script. The evaluation module only requires one directory per task:

```text
evaluation_runs/<run_name>/<task_id>/
  task.json          # recommended copy of the task row
  prompt.txt         # prompt actually sent to the agent
  response.txt       # final natural-language response
  artifacts/         # files generated by the agent
  result.json        # optional status/time/model metadata
  token_usage.json   # optional usage metadata
  history.jsonl      # optional audit trace
```

The prompt to send is normally `agent_prompt` from the task row. If the task has fixtures, upload or mount them for the agent and record the actual file paths in `prompt.txt` or `task.json`.

The optional `sandbox/` package can produce this layout in environments with access to the required sandbox SDK/service:

```bash
enterprise-clawbench-sandbox run \
  --tasks construction_runs/public_session_full_000000000000000000/15_export/eval_tasks.from_task_pack.jsonl \
  --agent deepagents \
  --model claude-sonnet-4-6 \
  --workers 4
```

External users can bypass `sandbox/` and produce the run directory with their own agent runtime.

## Evaluation Quickstart

The repository includes one sanitized reference run:

```text
example_runs/public_session_deepagents_sonnet/
```

Judge an agent run:

```bash
cd evaluation
enterprise-clawbench-eval judge-run \
  --tasks ../construction_runs/public_session_full_000000000000000000/15_export/eval_tasks.from_task_pack.jsonl \
  --run-dir ../example_runs/public_session_deepagents_sonnet \
  --out-dir ../outputs/example_public_session_judge \
  --base-url https://your-openai-compatible-endpoint/v1 \
  --text-judge-model claude-sonnet-4-6 \
  --visual-judge-model claude-sonnet-4-6
```

Without `--force`, `judge-run` skips cases that already have `enterprise_clawbench_judge_result.json` in the sandbox run directory. Add `--force` to recompute judge results.

See [docs/evaluation_protocol.md](docs/evaluation_protocol.md) for expected run layout and judge routing behavior. See [docs/environment_setup.md](docs/environment_setup.md) for Python, Playwright, system-tool, API-key, and optional sandbox-SDK setup. See [docs/release_reproduction_guide.md](docs/release_reproduction_guide.md) for the end-to-end release workflow.

## Notes

- Secrets are never stored in configs. Provide judge/construction keys through environment variables.
- The public repository tracks only one sanitized raw-session example: `raw_session_example/000000000000000000`.
- The construction pipeline is self-contained and does not import from the private research workspace.
- The sandbox package is a thin local wrapper around the installed `sandbox_sdk`; generated run evidence stays under ignored `evaluation_runs/`.

## Contact

Please open a GitHub issue for questions or feedback.
