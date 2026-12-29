# 07 — Troubleshooting

| Symptom | Diagnose | Action |
|---|---|---|
| Browser executable missing | Browser installation separate from pip | Install Chromium |
| HTTP failure | Wrong base URL, route or deployment | Verify target and response |
| Strict mode violation | Locator matches multiple elements | Scope to the intended semantic region |
| Language mismatch | State or outdated deployment | Inspect document lang, translation attributes and reload behavior |
| Overflow | Viewport-specific layout | Reproduce exact width, inspect screenshot and offending element |
| Missing artifact | Workflow upload step or report path | Inspect job logs and reports directory |
| Node 20 warning | Action runtime, not Python | Check action metadata; v6 upload uses Node 24 |

Reproduce with a focused test, `-vv -x --headed` where supported. For deeper diagnostics add `--tracing retain-on-failure`; traces are local unless workflow upload paths are configured to include them. Inspect screenshots, DOM and network evidence; sanitize any sensitive data before sharing.

Classify product defects, test defects, environment failures and third-party outages separately. Example: the historical report failure was a duplicate .qa-report selector; a unique #latest-report contract resolved it. Do not add blanket retries to conceal defects.
