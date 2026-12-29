# 04 — Coverage and traceability

| Test class | Cases | Risk addressed |
|---|---:|---|
| TestLocalization | 35 | Responsive layout, translation switching and persistence |
| TestCatalog | 1 | Expected product cards and 15 purchase URLs |
| TestKeyboardAccess | 1 | Skip-link access |
| TestPageStructure | 7 | Main heading, footer, titles and unique IDs |
| TestNavigation | 12 | Shared navigation and five visitor journeys |
| TestResilience | 14 | No-JavaScript fallback and uncaught page errors |
| TestQualityReporting | 1 | Dashboard totals, grouping and translation |
| TestVisualEvidence | 17 | Screenshot capture |
| Total | 88 | Chromium regression |

Seven pages, four widths (320, 375, 768, 1440), two languages. Not every test runs every combination. Visual evidence produces three homepage captures plus 28 bilingual page captures; these are not pixel comparisons. Catalog checks destinations, not external availability or payment. Runtime error checks are not a complete console or network audit. See [strategy](../TEST-STRATEGY.md).

**Checkpoint:** distinguish case count, requirement coverage and confidence. 100% passing is not 100% coverage.
