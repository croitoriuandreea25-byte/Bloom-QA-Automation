# 01 — Getting started

## Prerequisites

Git, Python 3.12, terminal access, internet access to install dependencies and reach the public target. Repository access is required while private. No production credentials are needed.

```sh
git clone https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation.git
cd Bloom-QA-Automation
python -m venv .venv
````

Activate on macOS/Linux: `source .venv/bin/activate`. On Windows PowerShell: ` .\.venv\Scripts\Activate.ps1` (without leading space). If policy blocks activation, use the environment's Python executable directly.

```sh
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest --collect-only -q
python -m pytest tests/test_accessibility.py --base-url https://bloomcreativestudio.croitoriu-andreea25.workers.dev -v
```

Linux may require `python -m playwright install --with-deps chromium` with appropriate system permissions. Collection should show 88 cases at this revision. A single keyboard test is a useful first run; it is not a full accessibility audit.

Run all cases with `python -m pytest --base-url https://bloomcreativestudio.croitoriu-andreea25.workers.dev`. To watch a browser, add `--headed` on a machine with a graphical session. Use `--base-url` to select an authorized staging deployment. Never run intrusive tests against third-party checkout systems.

**Checkpoint:** explain the difference between installing the Python package and installing the browser binary.
