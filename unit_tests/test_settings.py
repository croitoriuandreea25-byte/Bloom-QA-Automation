"""Configuration contract tests; no browser required."""
import pytest
from config.settings import load_settings


def test_production_default():
    assert load_settings(environ={}).environment == "production"


def test_local_profile():
    assert load_settings({"environment":"local"}, {}).base_url == "http://localhost:8000"


def test_staging_requires_url():
    with pytest.raises(ValueError):
        load_settings({"environment":"staging"}, {})


def test_override_priority():
    assert load_settings({"base_url":"https://cli.example/"}, {"BLOOM_BASE_URL":"https://env.example"}).base_url == "https://cli.example"


def test_environment_overrides():
    s = load_settings(environ={"BLOOM_ENV":"staging","BLOOM_BASE_URL":"https://stage.example","BLOOM_BROWSER":"firefox","BLOOM_HEADLESS":"false","BLOOM_TIMEOUT_MS":"5000"})
    assert (s.browser,s.headless,s.timeout_ms) == ("firefox",False,5000)


@pytest.mark.parametrize("env", [{"BLOOM_ENV":"unknown"},{"BLOOM_BASE_URL":"ftp://example.com"},{"BLOOM_BASE_URL":"https://user:pass@example.com"},{"BLOOM_BROWSER":"invalid"},{"BLOOM_HEADLESS":"maybe"},{"BLOOM_TIMEOUT_MS":"0"},{"BLOOM_TIMEOUT_MS":"abc"}])
def test_invalid_settings(env):
    with pytest.raises(ValueError):
        load_settings(environ=env)
