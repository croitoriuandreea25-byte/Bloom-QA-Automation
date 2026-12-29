# 06 — CI and reporting

[Workflow](../.github/workflows/qa.yml) runs on pushes and manual dispatch, on Ubuntu 24.04 with Python 3.12. It uses read-only repository permissions, installs Chromium and runs pytest against BLOOM_BASE_URL or the public Worker URL. Artifact upload uses v6 (Node.js 24) and runs even when tests fail.

```sh
python -m pytest --base-url https://bloomcreativestudio.croitoriu-andreea25.workers.dev --html=reports/index.html --self-contained-html --junitxml=reports/junit.xml
```

HTML is human-readable; JUnit XML is machine-readable; screenshots support manual inspection. CI stores reports as qa-evidence for 14 days. GitHub access may be required. Read collection totals, pass/fail/skip counts, duration and failure details before reporting success.

The website dashboard is a recorded snapshot, not automatically synchronized. Record automation SHA, target URL, application SHA when available, run ID and date. Never substitute the automation SHA for the deployed application SHA. A docs-only commit may trigger a new run; report the actual completed result.

Release gate: all applicable checks pass on the intended deployment, manual visual/bilingual review complete, critical/high defects resolved and residual risks accepted.
