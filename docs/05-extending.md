# 05 — Extend the framework

Start with a risk and expected behavior. Choose the responsible test module; reuse the bloom fixture and PAGES constant. Keep one scenario focused on one coherent behavior. Add a docstring describing why it matters.

## Example exercise: official branding

This is a proposed independent regression, not part of the current 88 cases. It requires the official logo deployment.

```python
import pytest
from playwright.sync_api import expect
from tests.constants import PAGES

class TestBranding:
    @pytest.mark.parametrize("name", PAGES)
    def test_logo_loads(self, bloom, name):
        """Protect the official brand asset on each page."""
        bloom.open(name)
        logo = bloom.page.locator("nav .official-logo")
        expect(logo).to_be_visible()
        expect(logo).to_have_attribute("src", "Logo.webp")
        bloom.page.wait_for_function(
            "() => { const i = document.querySelector('nav .official-logo'); "
            "return i && i.complete && i.naturalWidth > 0; }"
        )
```

The final assertion waits for the image to decode rather than assuming visibility means successful loading. Save as tests/test_branding.py only after confirming the deployed contract. It would add seven cases; update documentation and dashboard contracts together.

Run the new module, then collect all tests and run the complete suite. Review failure messages, avoid weakening assertions to obtain green results, and update risk mapping and evidence counts.
