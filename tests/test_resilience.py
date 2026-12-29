"""Graceful fallback and uncaught JavaScript errors."""
import pytest
from playwright.sync_api import expect
from tests.constants import PAGES
from pages.bloom import BloomPage


class TestResilience:
    """Graceful fallback and uncaught JavaScript errors."""

    @pytest.mark.parametrize("name", PAGES)
    def test_no_javascript(self, browser, base_url, name):
        """Verify essential content and navigation remain available without scripts."""
        context = browser.new_context(java_script_enabled=False)
        try:
            page = context.new_page()
            BloomPage(page, base_url).open(name)
            expect(page.locator("main")).to_be_visible()
            expect(page.locator("#language")).to_be_hidden()
            expect(page.locator('nav a[href="testing.html"]')).to_be_visible()
        finally:
            context.close()

    @pytest.mark.parametrize("name", PAGES)
    def test_no_runtime_errors(self, bloom, name):
        """Verify language switching raises no uncaught JavaScript exceptions."""
        errors = []
        bloom.page.on("pageerror", lambda error: errors.append(str(error)))
        bloom.open(name)
        bloom.switch_language()
        bloom.switch_language()
        assert not errors
