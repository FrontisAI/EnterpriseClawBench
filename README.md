# EnterpriseClawBench

EnterpriseClawBench contains a file-driven benchmark construction pipeline and
an artifact-based evaluation pipeline for enterprise agent tasks.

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

The evaluation package scores externally produced agent outputs. It does not
run a sandbox; it validates task outputs, prepares text/visual evidence, runs
semantic judges, and writes report files.

## Repository Layout

```text
construction/            # benchmark construction package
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

The full run writes its final task pack under:

```text
../construction_runs/public_session_full_000000000000000000/13_pack_writer/
```

## Evaluation Quickstart

```bash
cd evaluation
python -m unittest discover -s tests -v
```

See [docs/evaluation_protocol.md](docs/evaluation_protocol.md) for expected
run layout and judge routing behavior.

## Notes

- Secrets are never stored in configs. Provide judge/construction keys through
  environment variables.
- The public repository tracks only one sanitized raw-session example:
  `raw_session_example/000000000000000000`.
- The construction pipeline is self-contained and does not import from the
  private FrontisBench workspace.
