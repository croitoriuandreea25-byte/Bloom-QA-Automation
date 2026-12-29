"""Language switching, responsive layout and persistence."""
import pytest
from playwright.sync_api import expect
from tests.constants import PAGES


class TestLocalization:
    """Language switching, responsive layout and persistence."""

    @pytest.mark.parametrize("name", ["index","collection","about","portfolio","case-studies","contact","testing"])
    @pytest.mark.parametrize("width", [320,375,768,1440])
    def test_localization_responsive(self, bloom, name, width):
        """Verify both languages and prevent horizontal overflow at each supported width."""
        page = bloom.page
        page.set_viewport_size({"width":width,"height":900})
        bloom.open(name)
        for lang in ["en","ro"]:
            expect(page.locator("html")).to_have_attribute("lang",lang)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            assert page.locator("[data-en][data-ro]").evaluate_all("(els,l)=>els.every(e=>e.textContent===e.dataset[l])",lang)
            bloom.switch_language()

    @pytest.mark.parametrize("name", PAGES)
    def test_language_title_and_footer(self, bloom, name):
        """Verify footer language switching, translated titles and persistence after reload."""
        bloom.open(name)
        page = bloom.page
        title = page.title()
        page.locator(".footer-language").click()
        expect(page.locator("html")).to_have_attribute("lang", "ro")
        assert page.title() == page.locator("title").get_attribute("data-ro")
        page.reload()
        expect(page.locator("html")).to_have_attribute("lang", "ro")
        bloom.switch_language()
        assert page.title() == title
