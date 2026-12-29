"""Screenshot capture for manual review, not visual comparison."""
import pytest
from playwright.sync_api import expect
from tests.constants import PAGES
from pathlib import Path


class TestVisualEvidence:
    """Screenshot capture for manual review, not visual comparison."""

    @pytest.mark.parametrize("width",[375,768,1440])
    def test_screenshot(self, bloom,width):
        """Capture the homepage at a representative viewport."""
        bloom.page.set_viewport_size({"width":width,"height":900})
        bloom.open("index")
        out=Path("reports/screenshots")
        out.mkdir(parents=True,exist_ok=True)
        bloom.page.screenshot(path=str(out/f"home-{width}.png"),full_page=True)

    @pytest.mark.parametrize("name", PAGES)
    @pytest.mark.parametrize("width", [375, 1440])
    def test_page_evidence(self, bloom, name, width):
        """Capture each page in both languages for manual visual review."""
        bloom.page.set_viewport_size({"width": width, "height": 900})
        bloom.open(name)
        out = Path("reports/screenshots")
        out.mkdir(parents=True, exist_ok=True)
        for lang in ["en", "ro"]:
            bloom.page.screenshot(path=str(out / f"{name}-{width}-{lang}.png"), full_page=True)
            bloom.switch_language()
