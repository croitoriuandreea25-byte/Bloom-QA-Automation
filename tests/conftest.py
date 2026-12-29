"""Inject resolved settings and isolated browser page into the page object."""
import pytest
from pages.bloom import BloomPage

@pytest.fixture
def bloom(page, settings):
    page.set_default_timeout(settings.timeout_ms)
    page.set_default_navigation_timeout(settings.timeout_ms)
    return BloomPage(page, settings.base_url)
