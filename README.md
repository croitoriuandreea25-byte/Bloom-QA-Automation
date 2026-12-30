# Bloom QA Automation

[![Browser QA](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions/workflows/qa.yml/badge.svg?branch=main)](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions/workflows/qa.yml)

Independent quality engineering portfolio by Andreea Alexandru. Python, Playwright and pytest regression testing for a bilingual creative studio and professional portfolio.

[Website](https://bloomcreativestudio.croitoriu-andreea25.workers.dev) · [Quality dashboard](https://bloomcreativestudio.croitoriu-andreea25.workers.dev/testing) · [Test strategy](TEST-STRATEGY.md) · [CI history](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions)

## System under test

[Bloom Creative Studio](https://bloomcreativestudio.croitoriu-andreea25.workers.dev) is a bilingual digital product showcase and professional quality engineering portfolio. It presents educational resources, family planners and illustrated books, with purchase destinations hosted by Gumroad. Its professional section presents QA experience, engineering case studies and automatically published test evidence.

The framework tests the public website independently of its private application repository.

## Testing objectives

- Protect product discovery and professional visitor journeys.
- Detect navigation, localization and responsive layout regressions.
- Verify expected product destinations and shared page behavior.
- Validate basic keyboard access and graceful degradation.
- Provide reproducible CI evidence and aggregate quality reporting.

## Functional scope

| Area | Automated validation |
| --- | --- |
| Home | Structure, navigation, localization, responsive layout and screenshot evidence |
| Collection | Catalog entries, edition labels and exact expected Gumroad destinations |
| About | Shared page checks and journey to QA evidence |
| Portfolio | Shared page checks and journey to QA evidence |
| Case studies | Shared page checks and journey to QA evidence |
| Contact | Professional and creative visitor journeys |
| QA dashboard | Report consistency, shared page checks and responsive layout |
| Shared components | Menu, footer, language persistence, document titles, unique IDs, no-JavaScript fallback and runtime exceptions |
| Configuration | Environment profiles, precedence and overrides |

Shared page checks apply across all seven pages. See the [risk-based test strategy](TEST-STRATEGY.md) for detailed coverage and release criteria.

## Scope boundaries

Checkout, payment processing, customer accounts, third-party availability, comprehensive WCAG compliance, pixel-based visual regression, performance/load testing, Firefox/WebKit and penetration testing are outside the current automated scope. Catalog tests validate expected links, not actual purchases. Screenshots support manual review rather than automated visual approval.

## Zero to Hero documentation

Start with the [complete learning path](docs/README.md), from installation and first test through architecture, coverage, extension, CI, troubleshooting and senior engineering decisions. The guide distinguishes implemented capabilities from proposed exercises.

## Coverage

**100 defined cases: 88 browser cases and 12 configuration unit cases.** Seven pages, four viewport widths (320, 375, 768 and 1440 px), English and Romanian, Chromium. The table below counts browser cases only.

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

Verified cross-repository baseline: **88/88 passed, 0 failed, 100%, 40.05 seconds** on 30 December 2026 ([run](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions/runs/52686409072)). Target: public Worker URL; exact deployed revision not recorded.

CI uploads HTML, JUnit XML and screenshots in the qa-evidence artifact for 14 days. Downloads may require GitHub access.

Automatic aggregate reporting is implemented; see [publication guide](docs/10-automatic-reporting.md). Configuration tests: 12/12 passed in the same recorded run.

## Technology stack

Python 3.12 in CI, Playwright 1.51.0, pytest 9.0.3, pytest-playwright 0.10.0, pytest-html 4.1.1 and GitHub Actions. See [requirements.txt](requirements.txt) for direct dependency pins.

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

Full WCAG audit, external link availability, Firefox/WebKit, visual comparison and performance testing remain planned. No checkout transactions, customer data or private application source are included. A passing run does not establish visual approval or full accessibility.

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

## CI/CD and security

The test job runs configuration and browser tests and uploads evidence. A separate publication job receives the restricted cross-repository secret and publishes aggregate JUnit results only. The [release security audit](.github/workflows/release-audit.yml) checks Python dependencies and common credential patterns in reachable Git history. These checks do not constitute a comprehensive security assessment.

[Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Release readiness](docs/11-release-readiness.md)

## Publication and security boundaries

Public contributions run unprivileged tests on pull requests; the report publisher runs only on trusted main-branch push or manual dispatch. Historical screenshots and logs must be approved or removed before changing visibility. The automated credential scans are pattern-based, not proof of absence of private data. See [release readiness](docs/11-release-readiness.md).

## Website release integration

Website changes trigger the independent security audit and, after deployed asset verification, this browser suite. The website repository also has a shared local pre-deployment gate; Cloudflare must be configured to execute it before deployment. Report-only commits do not retrigger independent QA. See the live quality dashboard for current evidence; the baseline above is historical.
