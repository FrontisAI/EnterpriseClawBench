# EnterpriseClawBench Construction Pipeline

This package builds a benchmark task pack from raw enterprise session
directories. It is deliberately file-driven: every stage reads files
from the previous stage and writes its own stage directory plus
`_stage_manifest.json`. A stage can be rerun with `--force` without requiring
in-memory state from earlier stages.

## Design contract

- Keep the pipeline self-contained under this package. Production-proven
  cleaning and enrichment logic is vendored into `enterprise_clawbench_construction/construction_core/`;
  release code must not import from the private FrontisBench/frontis-bench workspace.
- Do not preserve legacy CLI behavior or old fixed-size subsets.
- Do not force a target count such as 852 or 120. The output size is whatever
  survives the configured automated construction stages.
- Keep the human-audited kept120 flow out of this pipeline.
- Communicate between stages only through files under `run_dir`.
- Read raw sessions in place from `input.raw_session_dir`; do not copy whole
  raw session directories as a pipeline stage.
- Keep raw-session protocol handling minimal: required `history.jsonl`,
  optional `messages.json`, user-uploaded inputs, expected outputs, and shallow
  preflight checks only.
- Public smoke and reproduction runs use exactly one bundled raw session:
  `../raw_session_example/000000000000000000` when commands are run from
  `construction/`.
  Other local snapshots are development references only.

## Stage map

| Stage | Main input | Main output | Notes |
|---|---|---|---|
| `00_inventory` | raw session dir | `session_inventory.jsonl` | Records available source sessions. |
| `01_extract_turns` | raw session dirs (`history.jsonl`, optional `messages.json`) | `turn_units.jsonl`, `tool_steps.jsonl` | Reuses proven turn extraction logic after adapting session logs to trace records. |
| `02_segment_instances` | turn units | `task_instances.jsonl` | Reuses proven boundary segmentation. Formal runs use LLM boundary resolution; offline smoke may disable LLM. |
| `03_mechanical_checks` | task instances | `mechanical_gate_report.json` | Runs local length, fixture, redaction, and network gates from `construction_core`. |
| `04_mechanical_join` | mechanical work outputs | `mechanical_usable.jsonl` | First intersection of mechanical conditions. |
| `05_self_contained` | mechanical usable rows | `self_contained.jsonl` | Requires LLM construction; no offline bypass. |
| `06_prompt_rewrite` | self-contained rows | `benchmark_prompts.jsonl` | Normalizes prompt/task ids and fixture paths. |
| `07_taxonomy` | rewritten prompts | `taxonomy_assigned.jsonl` | Uses LLM role-function classification when enabled. |
| `08_skill_subclass` | taxonomy rows | `subclass_assigned.jsonl` | Assigns reusable skill-route subclasses. |
| `09_deliverables` | subclass rows | `deliverables.jsonl` | Infers expected output type. |
| `10_rules` | deliverable rows | `tasks_with_rules.jsonl` | Generates hard rule checks only. |
| `11_semantic_rubric` | rules rows | `eval_tasks.ready.jsonl` | Prepares input evidence and generates the fixed five-dimension `semantic_rubric`. |
| `12_candidate_selection` | ready rows | `selected_tasks.jsonl` | Keeps all by default; optional max only for debugging. |
| `13_pack_writer` | selected rows | task-pack directory | Writes `prompt.md`, `metadata.json`, `rules.json`, `rubric.json`, `fixtures/`. |
| `14_pack_validate` | task pack | `validation_summary.json` | Checks required files, five-dimension rubric, and local fixture links. |
| `15_export` | task pack | `eval_tasks.from_task_pack.jsonl` | Exports the task pack to the runtime JSONL view. This is not sandbox execution preflight. |

Intermediate mechanical checker files are retained under `_mechanical_work/`
inside the run directory for traceability. The public construction outputs are
the numbered stage directories above.

## Formal run

```bash
cd /path/to/EnterpriseClawBench/construction
export DMX_API_KEY='...'
python -m enterprise_clawbench_construction.cli run \
  --config configs/construction_default.yaml
```

For the public release session, use:

```bash
python -m enterprise_clawbench_construction.cli run \
  --config configs/public_session_full.yaml \
  --force
```

This starts from `../raw_session_example/000000000000000000` and writes:

```text
../construction_runs/public_session_full_000000000000000000/13_pack_writer/enterprise_clawbench_public_session/
../construction_runs/public_session_full_000000000000000000/15_export/eval_tasks.from_task_pack.jsonl
```

Run one stage again:

```bash
python -m enterprise_clawbench_construction.cli stage 11_semantic_rubric \
  --config configs/construction_default.yaml \
  --force
```

## Offline smoke

The smoke config expects a tiny raw session directory under
`/tmp/enterprise_clawbench_construction_smoke/raw_sessions/`. Tests create this
automatically. Manual smoke:

```bash
cd /path/to/EnterpriseClawBench/construction
python -m enterprise_clawbench_construction.cli list-stages
```

Offline smoke only verifies the raw-session and mechanical stages. Full pack
construction requires LLM stages and therefore a configured API key.

To smoke-test against curated real raw-session snapshots:

```bash
cd /path/to/EnterpriseClawBench/construction
python -m enterprise_clawbench_construction.cli run \
  --config configs/smoke_raw_examples.yaml \
  --force \
  --to-stage 04_mechanical_join
```

The input snapshots live in `../raw_session_example/` relative to
`construction/`.
The release smoke config filters this directory to `000000000000000000` via
`input.session_ids`; this is the only raw session intended for public
reproduction. It keeps only the raw session protocol surface needed by the
pipeline and intentionally excludes runtime caches, checkpoints, credentials,
dependency trees, and conversation history sidecars.

## Final pack shape

`13_pack_writer/<pack.name>/` contains task directories:

```text
0001_fb-.../
  prompt.md
  metadata.json
  rules.json
  rubric.json
  fixture_manifest.json
  fixtures/
```

This is the same runtime-friendly shape used by audited kept-task packs, but
generated entirely by the automated construction pipeline.
