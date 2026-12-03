# Doomed in the First Steps?

### Early failure prediction in AI coding agents from execution logs

**Rutgers University · Massive Data Mining (CS 550) · Fall 2026 · Group 07**

![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB) ![C++17](https://img.shields.io/badge/C%2B%2B-17-00599C) ![LightGBM](https://img.shields.io/badge/Model-LightGBM-16A34A) ![Research](https://img.shields.io/badge/Type-Course%20research-6B7280)

Can we identify a coding agent that is likely to fail before it finishes spending its execution budget? This research project mines SWE-bench Verified execution logs, predicts eventual failure using observed action prefixes, and retrospectively evaluates calibrated early-stopping policies. It also tests whether those policies transfer to unseen agent frameworks.

**4,965 runs** · **196,501 execution steps** · **3 agent frameworks** · **10 submissions**

| 0.723 AUROC | 9.83% character cost saved | 4.90% false stops |
| :---: | :---: | :---: |
| LightGBM at step 40, fixed cohort | Retrospective multi-checkpoint policy, α = 10% | Among eventual successes, same policy |

[Architecture](#architecture) · [Results](#results) · [Interactive explorer](#interactive-results-explorer) · [Reproduce](#reproduce-the-study) · [Research report](docs/Research_Report.pdf) · [Presentation](docs/Presentation.pdf)

## Architecture

![Execution logs to descriptive analysis, task-disjoint prefix prediction, calibration and transfer evaluation](assets/architecture.png)

The project has two distinct analysis paths: whole-run patterns are descriptive, whereas predictive features are fit within training folds and use only observed prefixes. Task-disjoint splits prevent repeated benchmark tasks from leaking across outer partitions. Calibration uses reserved scores; held-out replay evaluates first-stop decisions without running a live agent.

## What we built

- Native parsers for SWE-agent, OpenHands and mini-SWE-agent; normalized action/outcome tokens, run labels and character counts.
- PrefixSpan mining, task-difficulty analysis, MinHash/LSH candidates with exact Jaccard verification, and C++17 exact-window benchmarking.
- Prefix models (logistic regression, LightGBM, GRU), fixed-cohort and deployment-cohort evaluation, ablations and shuffled-label checks.
- Split-conformal stopping thresholds, retrospective cost replay and held-framework transfer evaluation.
- Streamlit held-out replay for locally generated artifacts and a lightweight aggregate results explorer for this repository.

## Results

![LightGBM and comparison models across fixed checkpoints; observed stopping trade-offs and held-framework AUROC](assets/results.png)

The fixed-cohort comparison uses the same 2,018 runs at every checkpoint. Error bars are sample standard deviations over outer folds, not confidence intervals. At step 20, same-task pair AUROC is 0.709, suggesting predictive signal beyond task difficulty.

<!-- results:start -->

| Result | Value |
| --- | --- |
| Fixed-cohort LightGBM AUROC at t=5 / 20 / 40 | 0.653 ± 0.021 / 0.675 ± 0.017 / 0.723 ± 0.033 |
| Same-task pair AUROC at t=20 | 0.709 |
| Multi-checkpoint policy, α=0.10 | 9.83% character cost saved, 16.69% failures caught, 4.90% false stops [4.16%, 5.76%] |
| Held-framework AUROC at t=20 | OpenHands 0.577, SWE-agent 0.622, mini-SWE-agent 0.535 |
| Transfer failure | OpenHands 24.38% false stops at t=20 and α=0.10. Zero retained pattern overlap |
| Highest fixed-cohort AUROC at t=10 / 20 | LightGBM 0.671 ± 0.026 / Bag LR 0.678 ± 0.024 |
| Multi-checkpoint policy, α=0.05 | 5.02% character cost saved and 2.25% false stops |
| Highest-savings singles at α=0.05 / 0.10 | step 5 (7.94% saved, 5.03% eligible false stops) / step 5 (17.66% saved, 10.03% eligible false stops) |
| Best singles within the observed eligible budget at α=0.05 / 0.10 | step 15 (6.12% saved, 4.90% eligible false stops) / step 10 (10.98% saved, 9.96% eligible false stops) |

Realized multi-checkpoint false stops stayed below α. The measured savings are a conservative floor for feasible threshold relaxation on this replay cohort. Pattern indicators and archetype similarity show no consistent incremental prediction gain. The signal persists within difficulty bins and within same-task pairs.

At 23,456 windows, LSH checks 7,640,309 of 275,080,240 possible pairs at 98.57% recall. Candidate versus exact-pair slopes are 1.97 and 2.00. Runtime slopes are 1.56 and 1.57. Compiled exact search takes 7.26 s versus 7.65 s for LSH. The intended asymptotic benefit depends on sparse candidate growth.

[Numeric source](results/metrics.json) · [Phase 8 tables](report/phase8_report.md)

<!-- results:end -->

### What did not generalize

The OpenHands transfer experiment reached 24.38% false stops at step 20 for a 10% target. Pattern indicators and archetype similarities did not consistently improve prediction; retained patterns did not overlap across frameworks. The native exact-window benchmark was slightly faster than LSH at the largest tested size despite substantial candidate reduction. These negative results are part of the study, not omitted exceptions.

### Interpretation

AUROC measures ranking discrimination, not accuracy. The false-stop rate counts successful runs that the policy would interrupt; α is a calibration target, not a deployment guarantee. Character savings estimate text volume avoided in offline replay, not measured tokens, dollar cost, GPU time or live latency. Human action/outcome agreement and archetype naming were pending in the submitted manuscript.

## Interactive results explorer

The lightweight explorer reads aggregate CSVs shipped here, so it requires no trace downloads, saved models or API keys. It is distinct from the original per-run replay.

```bash
python3 -m venv .venv-explorer
source .venv-explorer/bin/activate
python -m pip install -r requirements-explorer.txt
python -m streamlit run portfolio_app.py
```

Compare checkpoint AUROC, calibration targets and held-framework performance. For the original real-run replay, reproduce the full study locally and run `make demo`. See [reproduction guide](docs/REPRODUCING.md).

## Reproduce the study

Python 3.11, a C++17 compiler, GNU Make, and Tectonic or a TeX distribution with `latexmk` are required for the complete pipeline. An internet connection and access to the upstream trace sources are needed.

```bash
make setup
make test
make quick    # isolated ~500-run smoke pipeline
make all      # full download, analysis, figures, tables, report
make demo     # local held-out replay after full analysis
```

The original data-acquisition and training code are retained. Real-trace fixtures, replay snapshots, saved models and certain derived run-level outputs are intentionally not bundled; regenerate them locally. The original fixture tests skip if the optional excerpts are absent. Review [data sources and labels](DATA_CARD.md), [reproduction steps](docs/REPRODUCING.md), and [scope deviations](DEVIATIONS.md).

## Repository map

```text
agent-failure-prediction/
├── assets/              # portfolio architecture and result graphics
├── configs/             # pinned cohort and experiment configuration
├── docs/                # report, presentation, publication and setup guides
├── figures/             # original research figures
├── report/              # LaTeX manuscript, references, checkpoint reports
├── results/             # retained aggregate tables and metrics
├── scripts/             # experiment orchestration and report generation
├── slides/              # original presentation outline
├── src/atm/             # parsing, mining, clustering, prediction, calibration
├── tests/               # original tests + synthetic parser and metric tests
├── portfolio_app.py     # aggregate-results explorer
├── streamlit_app.py     # original local held-out replay entry point
└── Makefile             # reproducible pipeline
```

## Authors and attribution

Aryan Nagwekar · Niyam Momaya · Navneet Deswal — Rutgers University, Massive Data Mining, Fall 2026. This is collaborative course research; the results are team-level achievements. Individual contribution descriptions should be confirmed by all authors before publication.

The study uses [SWE-bench Verified](https://www.swebench.com/) logs and [the pinned upstream experiments repository](https://github.com/SWE-bench/experiments/tree/40f164d5b8f1d249bf95a6df8b74b577fd8e519d). Research references are in [references.bib](report/references.bib). No open-source license is asserted here pending agreement of the authors and a review of upstream rights. See [release checklist](docs/PUBLISHING.md) and [release notes](docs/RELEASE_NOTES.md).
