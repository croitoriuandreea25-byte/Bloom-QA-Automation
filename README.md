# Bloom QA Automation

[![Browser QA](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions/workflows/qa.yml/badge.svg?branch=main)](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions/workflows/qa.yml)

Independent quality engineering portfolio by Andreea Alexandru. Python, Playwright and pytest regression testing for a bilingual creative studio and professional portfolio.

[Website](https://bloomcreativestudio.croitoriu-andreea25.workers.dev) · [Quality dashboard](https://bloomcreativestudio.croitoriu-andreea25.workers.dev/testing) · [Test strategy](TEST-STRATEGY.md) · [CI history](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions)

## Coverage

**88 defined cases**, seven pages, four viewport widths, two languages, Chromium.

| Area | Cases |
| --- | ---: |
| Responsive localization | 28 |
| Catalog | 1 |
| Keyboard | 1 |
| Homepage screenshots | 3 |
| Page structure | 7 |
| Navigation and footer | 7 |
| Language persistence and titles | 7 |
| No JavaScript | 7 |
| Runtime errors | 7 |
| Visitor journeys | 5 |
| Quality report | 1 |
| All-page screenshot evidence | 14 |
| Total | 88 |

The expanded suite captures 28 additional screenshots across two languages and two widths. Screenshots are evidence for manual review, not pixel regression assertions.

## Execution evidence

Last verified completed baseline: **33/33 passed in 12.05 seconds**, 29 December 2026 ([run](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions/runs/52529354781)). The expanded 88-case suite has been committed; its result must be read from [the expanded run](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions/runs/52531356346). Defined cases are not necessarily passed cases.

CI uploads HTML, JUnit XML and screenshots in the qa-evidence artifact for 14 days. Downloads may require GitHub access.

## Architecture

```text
pages/bloom.py           Page object
tests/test_bloom.py      Parametrized regression suite
pytest.ini               Test discovery
requirements.txt         Pinned dependencies
.github/workflows/qa.yml CI and evidence
TEST-STRATEGY.md         Risk-based strategy
```

## Run locally

```sh
pip install -r requirements.txt
python -m playwright install chromium
pytest --base-url https://bloomcreativestudio.croitoriu-andreea25.workers.dev --html=reports/index.html --self-contained-html --junitxml=reports/junit.xml
```

Set repository variable BLOOM_BASE_URL to the intended deployment. The expanded suite requires the latest website navigation and report layout. Record the deployed revision when possible.

## Limitations and roadmap

Full WCAG audit, external link availability, Firefox/WebKit, visual comparison, performance and automatic public reporting remain planned. No checkout transactions, customer data or private application source are included. A passing run does not establish visual approval or full accessibility.
