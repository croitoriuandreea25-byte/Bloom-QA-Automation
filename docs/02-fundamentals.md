# 02 — Testing fundamentals

A test arranges a known starting state, performs an action and asserts an observable outcome. Pytest discovers test functions and methods named test_*. Playwright controls a browser; its expect assertions retry until the condition is satisfied or the timeout expires.

The shared bloom fixture wraps pytest-playwright's page fixture. Each test receives an isolated browser context by default, preventing language preferences from leaking between cases. The page object opens a route and checks HTTP success; that alone does not establish correct content.

## Read a real example

In [test_localization.py](../tests/test_localization.py), seven routes and four widths create 28 cases. Each case checks English and Romanian within one execution. This is 28 cases, not 56. The test compares rendered text to translation attributes and checks horizontal overflow. It does not prove linguistic accuracy.

## Assertions and locators

Use role/name locators for user-visible actions when stable; use explicit selectors for structural contracts. Avoid arbitrary sleeps. A strict locator must identify one element when clicking or checking visibility. A duplicate home link can be valid if one is branding and one is navigation.

**Exercise:** run localization with `-k localization_responsive -v`, inspect parameter IDs, and explain why one failing width should be reported independently.
