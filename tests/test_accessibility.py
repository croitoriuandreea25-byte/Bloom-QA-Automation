"""Basic keyboard access; not a full WCAG audit."""
import pytest
from playwright.sync_api import expect
from tests.constants import PAGES


class TestKeyboardAccess:
    """Basic keyboard access; not a full WCAG audit."""

    def test_keyboard(self, bloom):
        """Verify the first Tab reaches the skip-to-content link."""
        bloom.open("index")
        bloom.page.keyboard.press("Tab")
        expect(bloom.page.locator(":focus")).to_have_attribute("href","#main")
