# Bloom QA Automation

[![Browser QA](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions/workflows/qa.yml/badge.svg?branch=main)](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions/workflows/qa.yml)

Independent quality engineering portfolio by Andreea Alexandru. Python, Playwright and pytest regression testing for a bilingual creative studio and professional portfolio.

[Website](https://bloomcreativestudio.croitoriu-andreea25.workers.dev) · [Quality dashboard](https://bloomcreativestudio.croitoriu-andreea25.workers.dev/testing) · [Test strategy](TEST-STRATEGY.md) · [CI history](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions)

## Zero to Hero documentation

Start with the [complete learning path](docs/README.md), from installation and first test through architecture, coverage, extension, CI, troubleshooting and senior engineering decisions. The guide distinguishes implemented capabilities from proposed exercises.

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

Latest verified completed run: **88/88 passed, 0 failed, 100%, 49.61 seconds** on 29 December 2026 ([run](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions/runs/52545229692)). Target: public Worker URL; exact deployed revision not recorded.

CI uploads HTML, JUnit XML and screenshots in the qa-evidence artifact for 14 days. Downloads may require GitHub access.

Automatic aggregate reporting is implemented; see [publication guide](docs/10-automatic-reporting.md). Configuration tests: 12/12 passed in the same recorded run.

## Architecture

```text
pages/bloom.py           Page object
tests/conftest.py        Shared browser fixture
tests/constants.py       Shared routes
tests/test_*.py          Responsibility-based test classes
config/settings.py       Typed environment configuration
config/environments/     JSON environment profiles
unit_tests/              Configuration tests
scripts/publish_results.py Aggregate report publisher
pytest.ini               Test discovery
requirements.txt         Pinned dependencies
.github/workflows/qa.yml CI and evidence
TEST-STRATEGY.md         Risk-based strategy
```

## Configuration

Typed settings resolve CLI overrides, BLOOM_* environment variables and JSON profiles. See [configuration guide](docs/09-configuration.md). Run 12 configuration unit cases separately with `python -m pytest unit_tests -q`; browser coverage remains 88 cases.

## Run locally

```sh
pip install -r requirements.txt
python -m playwright install chromium
pytest --base-url https://bloomcreativestudio.croitoriu-andreea25.workers.dev --html=reports/index.html --self-contained-html --junitxml=reports/junit.xml
```

Hosted CI targets the public production site. For authorized local or staging runs, set BLOOM_BASE_URL locally; do not upload private evidence. The expanded suite requires the latest website navigation and report layout. Record the deployed revision when possible.

## Limitations and roadmap

Full WCAG audit, external link availability, Firefox/WebKit, visual comparison, performance remain planned. No checkout transactions, customer data or private application source are included. A passing run does not establish visual approval or full accessibility.

## Test responsibilities

| Module | Responsibility | Cases |
| --- | --- | ---: |
| [TestLocalization](tests/test_localization.py) | Language switching, responsive layout and persistence. | 35 |
| [TestCatalog](tests/test_catalog.py) | Product discovery and expected purchase destinations. | 1 |
| [TestKeyboardAccess](tests/test_accessibility.py) | Basic keyboard access; not a full WCAG audit. | 1 |
| [TestPageStructure](tests/test_structure.py) | Semantic page structure and unique identifiers. | 7 |
| [TestNavigation](tests/test_navigation.py) | Shared menu, footer and visitor journeys. | 12 |
| [TestResilience](tests/test_resilience.py) | Graceful fallback and uncaught JavaScript errors. | 14 |
| [TestQualityReporting](tests/test_reporting.py) | Consistent current QA evidence. | 1 |
| [TestVisualEvidence](tests/test_visual_evidence.py) | Screenshot capture for manual review, not visual comparison. | 17 |

Each test has a purpose docstring. Run a focused area with `pytest tests/test_navigation.py --base-url YOUR_URL`. The refactored suite collected and passed all 88 cases in the recorded run.
