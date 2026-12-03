# Reproducing the original study

This project studies whether observable early actions in SWE-bench Verified logs predict run failure and transfer across coding-agent frameworks.

## Reproduce the final study

Run `make all` from the repository root to build the analysis, figures, tables, slide outline, and NeurIPS-style PDF. Requirements are Python 3.11, a C++17 compiler, and Tectonic or a TeX distribution with `latexmk`. The command creates the Python environment when needed, downloads missing public traces, and reuses verified stage outputs.

Use `make quick` for an isolated smoke run on about 500 raw traces. Use `make demo` to launch the saved-model replay on localhost.

## Setup and pilot

```sh
make setup
make data
make inspect
make test
make normalize
```

Use Python 3.11. Set `PYTHON=/path/to/python3.11` if needed. Setup records the resolved dependency versions in `results/env.txt`. On macOS, LightGBM requires an OpenMP runtime when modeling begins. The Apple Silicon environment passed its import check using the library bundled with the pinned PyTorch wheel. [LightGBM installation guide](https://lightgbm.readthedocs.io/en/v4.6.0/Installation-Guide.html)

The Phase 1 inspection (generated locally: `results/phase1_inspection.txt`) shows native records and label joins. The pilot Parquet files are in `data/processed/pilot/`. Read the [pilot checks](../results/pilot/normalization_checks.csv) for the per-framework label balance.

## Expanded normalization

```sh
make data CONFIG=configs/expanded.yaml LIMIT=0
make normalize CONFIG=configs/expanded.yaml
```

The full-cohort inputs are cached under `data/raw/`. The pipeline writes `runs.parquet`, `steps.parquet`, and `collapsed_sequences.parquet` in `data/processed/`. The first two use the proposal schemas. The collapsed file keeps a singleton token unchanged and appends `×2` or `×3+` to runs of identical tokens. Raw step indices are zero-based.

[Per-submission checks](../results/normalization_checks.csv) compare the normalized failure rate to one minus the official resolve rate. Exclusions (generated locally: `results/normalization_skips.csv`) list unusable or officially ineligible instances. [Dataset summary](../results/data_summary.csv) groups runs and steps by framework and outcome, and other_bash diagnostics (generated locally: `results/other_bash_top30.csv`) list the most frequent unmatched commands.

The seeded validation file is `data/interim/validation_sample.csv`. Fill the `human_action` and `human_outcome` columns, then run `.venv/bin/python scripts/score_validation.py` to measure agreement.

[Data sources and labels](../DATA_CARD.md) · [Deviations](../DEVIATIONS.md)

## Task splits and sequential patterns

Run `make splits` for the audit and Phase 3 split manifests. Run `make phase4-report` to regenerate the Phase 4 analyses and the [checkpoint report](../report/phase4_report.md). Use `make test` for the parser, split, leakage, outcome, and pattern checks. The analysis targets use `configs/expanded.yaml` by default and reuse normalized Parquet files.

The validation scorer reads the hand-labeled CSV. Normalization preserves that file once it exists.

## Failure archetypes and prefix prediction

Run `make cluster`, `make predict`, and `make phase6-report` after Phase 3. The resulting [Phase 5–6 report](../report/phase6_report.md) includes the LSH benchmark, per-checkpoint model metrics, and LightGBM ablations. Phase 6 saves one model bundle per fold and checkpoint under `results/models/` along with held-out and calibration scores in `data/processed/prefix_predictions.parquet`.

## Fixed-cohort, stopping policy, and transfer

Run `make archetype-sweep window-benchmark archetype-refit cohorts calibrate transfer phase8-report` in order after Phase 6. This regenerates the [Phase 8 checkpoint](../report/phase8_report.md), including the fixed-cohort curve, paired archetype ablation, first-stop replay results, and task-disjoint framework transfer. Window benchmarking requires a C++17 compiler.

## Local replay and optional fixtures

Run `make all` before `make demo`, or restore the original `code/demo_assets/` and `code/results/models_revised/` locally from the submission ZIP if you have permission. The original replay requires real-run tokens, scores, thresholds and saved models, and is not the lightweight aggregate explorer. Do not publish restored files.

The original native parser fixtures can likewise be restored locally from `code/tests/fixtures/*.json`. Tests referencing those fixtures skip if absent. The full study's original submission logs reported 71 passing tests; that is historical evidence, not a fresh run of this release draft. See [release notes](RELEASE_NOTES.md) for the new packaging checks.

The main README's result markers are maintained by `scripts/09_writeups.py`. After a new study run, regenerate portfolio charts with `python scripts/portfolio_figures.py` (pandas and matplotlib). Regenerated detailed outputs should remain local until reviewed.
