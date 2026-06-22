# EnterpriseClawBench Leaderboard

Static public leaderboard for EnterpriseClawBench, a benchmark for evaluating coding agents on realistic enterprise workflows, file deliverables, and multimodal business artifacts.

## Public Page

https://frontisai.github.io/EnterpriseClawBench/

The page includes model-by-agent rankings, score-cost tradeoffs, task-category breakdowns, artifact-type analysis, and selected case studies.

## Repository Contents

- `index.html`: leaderboard page shell.
- `app.js`: client-side rendering logic.
- `styles.css`: page styling.
- `ecb-data.js`: generated leaderboard data bundle used by the page.
- `assets/`: fonts and public case-study assets.
- `scripts/build_ecb_data.py`: maintainer script for regenerating `ecb-data.js` from a prepared result bundle.
- `tests/`: lightweight static-site contract tests.

## View Locally

Open `index.html` directly in a browser, or serve the directory:

```bash
python3 -m http.server 8000
```

Then open:

```text
http://localhost:8000
```

## Regenerate Data

Maintainers can rebuild the generated leaderboard bundle from prepared result tables:

```bash
FRONTIS_BENCH_ROOT=/path/to/prepared/result/root \
ENTERPRISE_CLAWBENCH_FIGURES=/path/to/figure/data/root \
python3 scripts/build_ecb_data.py
```

Public viewers only need the checked-in `ecb-data.js`.

## Validate

Run the static-site tests before publishing:

```bash
python3 -m unittest discover -s tests -v
```

## Publishing

This branch is intended for GitHub Pages. After updating the checked-in static files, push to the publishing branch and wait for GitHub Pages to refresh.
