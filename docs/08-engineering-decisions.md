# 08 — Senior engineering decisions

## Design rationale

- Responsibility-based classes rather than one monolithic module: clearer ownership, focused execution and smaller review scope.
- Small page object and shared fixture: reuse common behavior without building an unnecessary framework on top of Playwright.
- Parametrization: systematic route/viewport coverage with independently reported failures.
- Independent black-box repository: separate release evidence from private website source. Public visibility requires owner approval.
- Explicit product URL assertions: detect accidental catalog changes without initiating purchases.
- Evidence-first reporting: report actual CI outcomes and acknowledge limits.

## Trade-offs and evolution

Current limitations include Chromium-only coverage, direct HTML routes, selector coupling, no automatic dashboard synchronization, no approved visual baselines and no full WCAG audit. Prioritize deployment traceability and stable contracts, then external image/link health and accessibility, then browser matrix and visual comparison. Introduce abstractions only when repeated behavior justifies them. Measure runtime and maintenance cost before parallelization.

## Interview discussion

Explain the fixture lifecycle, why a page object is not a test class, how parametrization changes collection, how to distinguish a product defect from a locator defect, and why green CI does not guarantee release readiness. Discuss the real 88-case suite rather than claiming unimplemented features. Describe how you would evolve it for a larger system with API and integration layers.

**Capstone:** propose a risk-based extension, implement a focused test, document its trade-offs, run CI, inspect evidence and update release criteria. The goal is maintainable engineering, not simply a larger test count.
