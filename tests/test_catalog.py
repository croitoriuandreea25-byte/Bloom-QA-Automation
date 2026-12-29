"""Product discovery and expected purchase destinations."""
import pytest
from playwright.sync_api import expect
from tests.constants import PAGES


class TestCatalog:
    """Product discovery and expected purchase destinations."""

    def test_catalog(self, bloom):
        """Verify seven products, fifteen exact purchase URLs and language persistence."""
        bloom.open("collection")
        page = bloom.page
        expect(page.locator("#catalog article")).to_have_count(7)
        ids = "mtjnzj cubhp uqyqcf dxwcvl rooxip ypcraa zuocau yzddjg oblilj jnkij itrbqu fkoqixg sydycs jppewp hoctty".split()
        assert set(page.locator("#catalog a").evaluate_all("a=>a.map(e=>e.href)")) == {"https://andreeacraft8.gumroad.com/l/"+x for x in ids}
        expect(page.locator('#catalog a[data-en="Romanian"]')).to_have_count(7)
        bloom.switch_language()
        bloom.open("portfolio")
        expect(page.locator("html")).to_have_attribute("lang","ro")
