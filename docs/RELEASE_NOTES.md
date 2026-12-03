# Portfolio release candidate

This package is a repackaging of the original Group 07 course submission. Core research implementation, experiment settings, and reported measurements are preserved; no new experimental performance is claimed.

## Changes

- Reworked README with architecture, empirical results, study limitations, authors, and reproducibility instructions.
- Added reproducible Graphviz and Matplotlib graphics (`assets/architecture.dot`, `scripts/portfolio_figures.py`) and the aggregate Streamlit explorer (`portfolio_app.py`).
- Kept the submitted presentation and nine-page research report; removed NetIDs and replaced the unverified “Under review” footer with course-project status in the PDF and LaTeX source. The PDF retains the original references and technical content. A fresh full TeX build could not be completed in the packaging environment because BibTeX was missing.
- Withheld upstream trace excerpts, per-run replay data, fitted models, raw inspection output, run-level decisions, large candidate tables and machine-local test logs. The original source pipeline can regenerate these locally. Original fixture tests now skip when the optional private excerpts are absent; added synthetic parser tests and aggregate metric checks.
- No license has been added; obtain coauthor consent, course approval where required and confirm upstream redistribution rights before publishing, including retained derived results and figures.

## Packaging checks

The 13 original pattern-mining/statistical tests and three new aggregate metric consistency tests passed (16 total). All Python source files were syntax-compiled, both portfolio graphics were rendered and inspected, README/document links were checked, and the original report's references and nine-page count were preserved. This is not an independent reproduction of the experiment. Full pipeline, original replay, new synthetic parser tests and interactive Streamlit explorer were not executed in this environment: Python 3.11 and several pinned dependencies (including ijson, pyarrow, datasketch and Streamlit) were not installed. The original submission's historical 71 passing tests are not presented as new verification.
