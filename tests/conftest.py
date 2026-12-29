"""Shared browser fixture for independent regression tests."""
import pytest
from pages.bloom import BloomPage

@pytest.fixture
def bloom(page, base_url):
    """Create a page object using pytest-playwright’s isolated page fixture."""
    return BloomPage(page, base_url)
