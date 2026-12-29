# 03 — Framework architecture

```mermaid
flowchart TD
  A[Responsibility-based test classes] --> B[Shared bloom fixture]
  B --> C[BloomPage page object]
  B --> D[pytest-playwright page fixture]
  C --> D
  D --> E[Chromium browser]
  E --> F[Bloom website]
  A --> G[pytest results]
  G --> H[HTML and JUnit reports]
  A --> I[Screenshot evidence]
  H --> J[GitHub Actions artifacts]
  I --> J
```

| Layer | Implementation | Responsibility |
|---|---|---|
| Scenarios | tests/test_*.py | Intent and assertions |
| Setup | tests/conftest.py | Construct BloomPage with isolated page and base URL |
| Shared routes | tests/constants.py | Route names |
| Browser abstraction | pages/bloom.py | Open HTML routes, validate response, switch language |
| Configuration | pytest.ini, requirements.txt | Discovery, imports and pinned direct dependencies |
| Orchestration | .github/workflows/qa.yml | Install, execute and publish evidence |

The page object is deliberately small: tests still access bloom.page directly. This avoids premature abstraction but exposes DOM details to tests. Extract repeated domain actions only when duplication or maintenance cost warrants it. Test assertions belong in scenarios unless they represent a universal invariant such as successful navigation.

There is no dependency injection container, custom browser factory, parallel execution or visual comparison engine. Do not claim these capabilities. The current design relies on pytest fixtures and plugin-provided lifecycle management.
