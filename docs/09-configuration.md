# 09 — Configuration management

The immutable Settings dataclass resolves CLI > BLOOM_* environment variables > JSON profile > optional defaults. Profiles: production (default), local (localhost:8000), staging (requires explicit URL). No secrets belong in JSON. .env.example is a reference, not automatically loaded.

```sh
python -m pytest
python -m pytest --bloom-env local
BLOOM_ENV=staging BLOOM_BASE_URL=https://stage.example python -m pytest
python -m pytest --base-url https://stage.example --browser chromium --headed --bloom-timeout-ms 15000
python -m pytest unit_tests -q
```

PowerShell: set $env:BLOOM_ENV and $env:BLOOM_BASE_URL before running pytest. Install the selected browser with python -m playwright install chromium (or firefox/webkit). CI remains Chromium-only. Explicit --browser supports Playwright's native browser selection; --headed overrides headless configuration. The timeout applies to page actions/navigation, not pytest or Playwright expect assertion timeouts. Configuration validation occurs before browser startup. The 12 configuration unit cases run separately from the 88 browser cases so the dashboard denominator remains unchanged.
