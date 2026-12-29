"""Semantic page structure and unique identifiers."""
import pytest
from playwright.sync_api import expect
from tests.constants import PAGES


class TestPageStructure:
    """Semantic page structure and unique identifiers."""

    @pytest.mark.parametrize("name", PAGES)
    def test_page_structure(self, bloom, name):
        """Verify one main, heading and footer, a title and unique IDs."""
        bloom.open(name)
        page = bloom.page
        expect(page.locator("main")).to_have_count(1)
        expect(page.locator("h1")).to_have_count(1)
        expect(page.locator("footer")).to_have_count(1)
        assert page.title().strip()
        ids = page.locator("[id]").evaluate_all("els => els.map(e => e.id)")
        assert len(ids) == len(set(ids))
