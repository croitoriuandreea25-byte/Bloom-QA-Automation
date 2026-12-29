# Bloom Creative Studio — Test Strategy

**Last reviewed:** 29 December 2026  
**System under test:** [Bloom Creative Studio](https://bloomcreativestudio.croitoriu-andreea25.workers.dev)  
**Approach:** Risk-based, independent browser automation and exploratory testing.

## 1. Purpose and quality objectives

Protect the bilingual creative storefront and professional QA portfolio against regressions in navigation, localization, responsive layout and product discovery. Provide reproducible, public evidence of engineering quality without exposing private application source or customer information.

## 2. Scope and risk-based coverage

| ID | Risk / requirement | Priority | Current automated evidence |
| --- | --- | --- | --- |
| LOC-01 | Incorrect English/Romanian content or document language | High | 28 page/viewport cases, both languages |
| UI-01 | Horizontal overflow on mobile or desktop | High | Same 28 cases |
| CAT-01 | Missing products or incorrect purchase destinations | Critical | One catalog test: seven cards, exact set of 15 Gumroad URLs, seven Romanian edition labels |
| LOC-02 | Language preference lost across pages | High | Catalog-to-portfolio persistence assertion |
| A11Y-01 | Keyboard users cannot reach main content | High | One test checks first Tab focuses skip link |
| VIS-01 | Homepage layout or presentation deteriorates | Medium | Three full-page screenshot captures for manual review |
| NAV-01 | Pages fail to load | High | HTTP success assertion when opening each tested HTML route |
| ABOUT-01 | Founder story, covers or calls to action regress | Medium | Existing About localization/overflow checks; dedicated CTA checks added; content and image checks planned |

The seven page targets are index, collection, about, portfolio, case-studies, contact and testing. The suite currently opens their .html routes directly. Navigation clicks are now included; clean-route and redirect coverage remains incomplete.

## 3. Test matrix

| Dimension | Current configuration |
| --- | --- |
| Browser | Chromium |
| Viewports | 320, 375, 768, 1440 px wide; 900 px high |
| Languages | English and Romanian |
| Runtime | Python 3.12 in CI, Ubuntu 24.04 |
| Target | Public Worker URL in hosted CI; local environment overrides supported |
| Test data | Public product identifiers and expected UI labels; no customer data |

The original 33-case baseline included 28 responsive/localization cases, one catalog case, one keyboard case and three screenshot cases. The expanded suite defines **88 cases**: 35 additional page-level checks (structure, navigation/footer, language/title persistence, no-JavaScript and runtime errors), five visitor journeys, one report check and 14 all-page screenshot cases. Expanded execution results are tracked in CI. Screenshot cases capture the homepage at 375, 768 and 1440 px and all seven pages at 375 and 1440 px in both languages; they do not compare pixels against a baseline.

## 4. Automation design

- [Page object](pages/bloom.py): centralizes URL navigation, HTTP response validation and language switching.
- [Responsibility-based test suite](tests/): pytest fixtures and parametrization, Playwright assertions and explicit expected catalog destinations.
- [Dependencies](requirements.txt): pinned direct dependencies, including Playwright 1.51.0 and pytest 9.0.3.
- [CI workflow](.github/workflows/qa.yml): push and manual dispatch, read-only repository permissions, Chromium installation, test execution and evidence upload even on failure.

Keep assertions independent of implementation where practical. Prefer accessible role/name locators for user journeys, explicit expected values for business-critical data, and isolated browser contexts. Avoid fixed sleeps and retries that conceal defects.

Configuration is covered by 12 separate unit cases. Dependency and reachable-history audits run in a separate workflow. Report publication runs in an isolated job and uses aggregate JUnit evidence.

## 5. Execution and evidence

Run locally:

```sh
pip install -r requirements.txt
python -m playwright install chromium
pytest --base-url https://bloomcreativestudio.croitoriu-andreea25.workers.dev --html=reports/index.html --self-contained-html --junitxml=reports/junit.xml
```

CI publishes the `qa-evidence` artifact containing HTML report, JUnit XML and homepage and all-page screenshots, with 14-day retention. Artifact downloads may require GitHub sign-in.

### Latest verified execution

| Metric | Result |
| --- | --- |
| Execution date | 29 December 2026 |
| Collected / passed | 88 / 88 |
| Failed | 0 |
| Test duration | 49.58 seconds |
| CI conclusion | Success |

[Verified run and artifacts](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions/runs/52542454817) · [Current execution history](https://github.com/croitoriuandreea25-byte/Bloom-QA-Automation/actions)

The recorded execution is a historical observation, not a live release guarantee. The run targeted the public Worker URL; the exact deployed application commit was not established. Re-run after deployments and record the application revision alongside the automation revision when available.

## 6. Release criteria and defect management

Proposed release gate: all applicable automated checks pass against the intended deployment; no unresolved critical or high-severity defects affecting core journeys; manual visual and bilingual review completed; remaining risks explicitly accepted. A green automation run alone is insufficient.

Classify defects as critical (core journey unavailable or unsafe), high (major functionality or accessibility blocked), medium (degraded experience with workaround), or low (minor cosmetic issue). Record URL, revision, browser, viewport, language, steps, expected/actual behavior and sanitized evidence. Reproduce, fix, retest and add regression coverage where appropriate. Track failures separately from environmental or third-party outages.

## 7. Manual and exploratory testing

Review typography, cover cropping, image loading, spacing, header/footer consistency, translation quality and language-specific covers. Exercise clean routes, menu links, About calls to action, recruiter journeys, keyboard focus order and mobile touch interactions. Validate external destination availability separately from href correctness. Record actual outcomes rather than assuming coverage from screenshots.

## 8. Limitations and improvement roadmap

| Priority | Planned improvement |
| --- | --- |
| P0 | Deployment revision traceability; post-deployment smoke checks; clean-route and navigation journeys |
| P1 | Dedicated About content and image checks; console error coverage beyond page exceptions; external link health; axe-core WCAG 2.2 AA checks plus manual accessibility review |
| P1 | Firefox and WebKit coverage; mobile device profiles; failure traces |
| P2 | Approved visual baselines with deterministic screenshot comparisons; performance budgets; broader security checks |

Current exclusions: checkout transactions, authenticated flows, customer data, payment processing, load testing and intrusive security testing. External Gumroad destinations are asserted as URLs, not tested as purchases or availability checks. Accessibility conformance, translation accuracy and visual quality are not established by the current automated suite.

## 9. Maintenance

Update the strategy and requirement-to-test mapping whenever routes, product catalog, language behavior or release risks change. Review evidence after each relevant deployment. Keep public reports sanitized and the private application repository separate.
