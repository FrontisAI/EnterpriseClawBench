# EnterpriseClawBench

EnterpriseClawBench is a benchmark for evaluating coding-agent systems on realistic enterprise workflows. The benchmark focuses on complete agent systems, including both the harness and the model, and covers workspace operation, file understanding, tool use, and artifact delivery.

[Leaderboard](https://frontisai.github.io/EnterpriseClawBench/) · [Overview](#overview) · [Usage](#usage) · [Contact](#contact)

## News

- EnterpriseClawBench public leaderboard is online.
- We release the benchmark construction and evaluation pipeline.
- We release a sanitized public session example and reference outputs for reproducing the evaluation workflow.

## Overview

EnterpriseClawBench evaluates coding agents on tasks that resemble real enterprise work: reading heterogeneous inputs, operating inside a workspace, using tools, and producing usable deliverables such as documents, spreadsheets, web pages, reports, and mixed artifacts.

Unlike model-only evaluations, EnterpriseClawBench reports harness-model systems. This makes it possible to compare not only base model capability, but also how different agent runtimes affect reliability, artifact delivery, cost, and latency.

The full benchmark is constructed from real enterprise agent sessions through a privacy-preserving pipeline. Since the original sessions contain proprietary information, this repository releases the construction/evaluation protocol, a sanitized public example session, reference outputs, and aggregate leaderboard results.

## Features

- Realistic enterprise workflows involving files, tools, and deliverables.
- Harness-model evaluation rather than model-only comparison.
- Support for text, document, spreadsheet, web, image, and mixed artifacts.
- Leaderboard views for score, cost, runtime, task categories, and artifact types.
- Privacy-aware construction pipeline from raw sessions to benchmark tasks.

## Leaderboard

View the public leaderboard:

https://frontisai.github.io/EnterpriseClawBench/

The leaderboard reports performance across agent harnesses, models, task categories, artifact types, cost, and runtime.

## Data & Privacy

EnterpriseClawBench is built from proprietary enterprise sessions. We do not release private sessions, private prompts, private files, or private full-benchmark artifacts.

This repository releases:

- a sanitized public session example;
- the construction pipeline;
- the evaluation pipeline;
- reference outputs for trying the evaluator;
- aggregate leaderboard data.

These materials are intended to reproduce the methodology and verify the scoring workflow without exposing private enterprise content.

## Repository Layout

The static leaderboard is published from this branch. The reusable pipeline code is maintained in the code release branch of the same repository.

```text
construction/        Benchmark construction pipeline
sandbox/             Agent sandbox runner interface
evaluation/          Local rule-based and semantic evaluation pipeline
raw_session_example/ Sanitized public session example
example_runs/        Reference outputs for evaluator reproduction
docs/                Setup, reproduction, and evaluation guides
```

## Usage

### Install

```bash
git clone https://github.com/FrontisAI/EnterpriseClawBench
cd EnterpriseClawBench
python -m venv .venv
source .venv/bin/activate
pip install -e construction
pip install -e evaluation
```

### Construct Benchmark Tasks from the Public Session

```bash
python -m enterprise_clawbench_construction.cli list-stages
python -m enterprise_clawbench_construction.cli run \
  --config construction/configs/public_session_full.yaml
```

### Evaluate Reference Outputs

```bash
python -m enterprise_clawbench_evaluation.cli run --help
```

### Sandbox Execution

The sandbox module documents the runtime interface used in our experiments. It may require service access that is not available to all external users. Users can still run the construction pipeline and evaluate the provided reference outputs.

## Local Leaderboard Preview

Open `index.html` directly in a browser, or serve this branch locally:

```bash
python3 -m http.server 8000
```

Then open:

```text
http://localhost:8000
```

## Validate

Run the static-site tests before publishing:

```bash
python3 -m unittest discover -s tests -v
```

## Contact

Please open a GitHub issue for questions or feedback.

## License

License information will be provided with the full code release.
