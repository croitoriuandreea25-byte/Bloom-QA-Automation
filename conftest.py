"""Configure pytest-playwright before browser fixtures are created."""
import pytest
from config.settings import load_settings


def pytest_addoption(parser):
    group = parser.getgroup("bloom")
    group.addoption("--bloom-env", choices=["local", "staging", "production"], default=None)
    group.addoption("--bloom-timeout-ms", type=int, default=None)


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    import sys
    explicit_browser = any(a == "--browser" or a.startswith("--browser=") for a in sys.argv[1:])
    try:
        settings = load_settings({
            "environment": config.getoption("bloom_env"),
            "base_url": config.getoption("base_url"),
            "browser": (config.getoption("browser") or [None])[0] if explicit_browser else None,
            "headless": False if config.getoption("headed") else None,
            "timeout_ms": config.getoption("bloom_timeout_ms"),
        })
    except ValueError as exc:
        raise pytest.UsageError(str(exc)) from exc
    config._bloom_settings = settings
    config.option.base_url = settings.base_url
    if not explicit_browser:
        config.option.browser = [settings.browser]
    config.option.headed = not settings.headless


@pytest.fixture(scope="session")
def settings(pytestconfig):
    return pytestconfig._bloom_settings
