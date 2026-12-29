"""Resolve and validate environment-specific execution settings."""
import json
import os
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

@dataclass(frozen=True)
class Settings:
    environment: str
    base_url: str
    browser: str
    headless: bool
    timeout_ms: int


def load_settings(overrides=None, environ=None):
    """Resolve explicit overrides > environment > profile > optional defaults."""
    overrides = overrides or {}
    env = os.environ if environ is None else environ
    profile = overrides.get("environment") or env.get("BLOOM_ENV", "production")
    if profile not in {"local", "staging", "production"}:
        raise ValueError(f"Unknown BLOOM_ENV: {profile}")
    data = json.loads((Path(__file__).parent / "environments" / f"{profile}.json").read_text(encoding="utf-8"))
    def resolve(key, default=None):
        value = overrides.get(key)
        return value if value is not None else env.get("BLOOM_" + key.upper(), data.get(key, default))
    url = resolve("base_url")
    parsed = urlsplit(url or "")
    if parsed.scheme not in {"http", "https"} or not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise ValueError("Set a valid HTTP(S) BLOOM_BASE_URL without credentials, query or fragment")
    browser = resolve("browser", "chromium")
    if browser not in {"chromium", "firefox", "webkit"}:
        raise ValueError("BLOOM_BROWSER must be chromium, firefox or webkit")
    raw = str(resolve("headless", True)).lower()
    if raw not in {"true", "false"}:
        raise ValueError("BLOOM_HEADLESS must be true or false")
    try:
        timeout = int(resolve("timeout_ms", 30000))
    except (ValueError, TypeError) as exc:
        raise ValueError("BLOOM_TIMEOUT_MS must be a positive integer") from exc
    if timeout <= 0:
        raise ValueError("BLOOM_TIMEOUT_MS must be a positive integer")
    return Settings(profile, url.rstrip("/"), browser, raw == "true", timeout)
