# Publication checklist

This is a release candidate, not a determination of redistribution rights. Start with a private GitHub repository.

1. Obtain consent from all three project authors and confirm Rutgers/course policy. Confirm individual contributions; do not imply sole authorship.
2. Review upstream data rights and third-party dependencies. The original data card did not establish a raw-trace redistribution license. Verify that retained aggregate data, figures (including normalized example replay plots), report and presentation may be shared. Choose a code license only with the authors' agreement.
3. Review the source and docs for confidential material. Real JSON fixtures, demo parquet, model bundles, raw command excerpts, run-level decisions and large candidate tables were withheld. Never add a local `data/` cache, secrets or unreviewed generated files.
4. Create an **empty private** repo named `agent-failure-prediction` under your GitHub account. Do not initialize it with a README or license. From the unzipped folder:

```bash
git init
git add .
git status --short
git diff --cached --stat
git commit -m "Prepare collaborative agent failure prediction research portfolio"
git branch -M main
git remote add origin https://github.com/niyammomaya/agent-failure-prediction.git
git push -u origin main
```

5. Check the rendered README and links. After approvals and review, switch the repo to public if desired, and pin it on the profile.

**Description:** Predicting AI coding-agent failure from execution logs using sequential pattern mining, machine learning and calibrated early-stopping policies.

**Topics:** agentic-ai, machine-learning, llm-agents, ai-infrastructure, swe-bench, data-mining, lightgbm, python, streamlit, ml-systems, early-stopping, ai-observability

**Optional Streamlit deployment:** After public release, configure a Streamlit app using `portfolio_app.py` as entrypoint. The lightweight explorer only uses pandas and Streamlit; to use a minimal deployment environment, deploy a separate app directory containing `portfolio_app.py`, `results/` and `requirements-explorer.txt` renamed to `requirements.txt`. The original `streamlit_app.py` requires local research artifacts and is not intended for an unrestricted public deployment.
