
import pytest

from api.config import load_api_settings


def test_load_api_settings_with_defaults(monkeypatch):
    monkeypatch.delenv("API_BASE_URL", raising=False)
    monkeypatch.delenv("API_TIMEOUT", raising=False)

    settings = load_api_settings()

    assert settings.base_url == "http://127.0.0.1:8000"
    assert settings.timeout == 10_000
    assert settings.headers == {
        "Accept": "application/json",
        "Content-Type": "application/json",
    }


def test_load_api_settings_with_custom_values(monkeypatch):
    monkeypatch.setenv(
        "API_BASE_URL",
        "https://api.example.com/",
    )
    monkeypatch.setenv("API_TIMEOUT", "15000")

    settings = load_api_settings()

    assert settings.base_url == "https://api.example.com"
    assert settings.timeout == 15000


@pytest.mark.parametrize(
    "invalid_url",
    [
        "ftp://example.com",
        "not-a-url",
        "https://",
        "https://example.com?test=true",
        "https://example.com#fragment",
    ],
)
def test_invalid_api_base_url(monkeypatch, invalid_url):
    monkeypatch.setenv("API_BASE_URL", invalid_url)

    with pytest.raises(ValueError, match="API_BASE_URL"):
        load_api_settings()


@pytest.mark.parametrize(
    "invalid_timeout",
    [
        "abc",
        "0",
        "-100",
        "",
    ],
)
def test_invalid_api_timeout(monkeypatch, invalid_timeout):
    monkeypatch.setenv("API_TIMEOUT", invalid_timeout)

    with pytest.raises(ValueError, match="API_TIMEOUT"):
        load_api_settings()


def test_api_settings_are_immutable(monkeypatch):
    settings = load_api_settings()

    with pytest.raises(AttributeError):
        settings.timeout = 20000
