"""Shared menu, footer and visitor journeys."""
import pytest
from playwright.sync_api import expect
from tests.constants import PAGES


class TestNavigation:
    """Shared menu, footer and visitor journeys."""

    @pytest.mark.parametrize("name", PAGES)
    def test_navigation_and_footer(self, bloom, name):
        """Verify shared menu destinations and access to the quality dashboard."""
        bloom.open(name)
        page = bloom.page
        for target in PAGES:
            expect(page.locator(f'nav div a[href="{target}.html"]')).to_have_count(1)
        expect(page.locator('footer a[href="testing.html"]')).to_have_count(1)
        page.locator('nav a[href="testing.html"]').click()
        expect(page.locator("h1")).to_contain_text("Quality")

    @pytest.mark.parametrize("name,selector", [
        ("about", 'main a[href="testing.html"]'),
        ("portfolio", 'main a[href="testing.html"]'),
        ("case-studies", 'main a[href="testing.html"]'),
        ("contact", 'main a[href="portfolio.html"]'),
        ("contact", 'main a[href="collection.html"]'),
    ])
    def test_primary_journeys(self, bloom, name, selector):
        """Follow a primary visitor link and verify its destination."""
        bloom.open(name)
        link = bloom.page.locator(selector).first
        expect(link).to_be_visible()
        target = link.get_attribute("href")
        link.click()
        expect(bloom.page.locator("main")).to_be_visible()
        assert bloom.page.url.split("?")[0].rstrip("/").endswith((target, target.removesuffix(".html")))
