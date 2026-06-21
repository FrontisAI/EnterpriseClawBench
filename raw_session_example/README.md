# Raw Session Examples

This directory contains small, curated snapshots of real raw session
directories. They are intended for construction-pipeline smoke tests and raw
session protocol checks.

The examples were copied from an internal raw session store shaped like:

```text
<raw_session_root>/<session_id>/
```

They preserve the session-facing structure used by the construction pipeline:

- `history.jsonl`
- `inputs/`

Heavy or unsafe runtime-only data was intentionally excluded:

- `checkpoint.sqlite*`
- `.cache/`, `.npm/`, `.local/`
- `.lark-cli/`
- `.work/`
- `.openclaw/`
- `.deepagents_runtime/`, `.deepagents_state/`
- `memory/`, `memory_compact/`
- nonessential conversation sidecars unless explicitly needed for the public
  example
- dependency trees and transient artifacts

## Included Sessions

| session_id | Why included | Notes |
|---|---|---|
| `000000000000000000` | Public reproduction session | Sanitized visual/product session with image fixtures. |

These snapshots are not the final benchmark task pack. They exist only so the
construction pipeline can be tested from realistic raw session directories.
Formal construction can point `input.raw_session_dir` at a larger raw session
root and use those files in place; it should not copy whole sessions as an input
preparation step.
