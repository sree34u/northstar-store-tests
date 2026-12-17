import pytest

from config.settings import load_settings

pytestmark = pytest.mark.unit

def set_valid_environment(monkeypatch):
    monkeypatch.setenv(
        "BASE_URL",
        "https://www.saucedemo.com/"
    )
    monkeypatch.setenv("SAUCE_USERNAME", "test_user")
    monkeypatch.setenv("SAUCE_PASSWORD", "test_password")


def test_load_settings_successfully(monkeypatch):
    set_valid_environment(monkeypatch)

    settings = load_settings()

    assert settings.base_url == "https://www.saucedemo.com/"
    assert settings.sauce_username == "test_user"
    assert settings.sauce_password == "test_password"
    assert settings.headless is True


@pytest.mark.parametrize(
    "missing_variable",
    [
        "BASE_URL",
        "SAUCE_USERNAME",
        "SAUCE_PASSWORD",
    ],
)
def test_missing_required_environment_variable(
    monkeypatch,
    missing_variable,
):
    set_valid_environment(monkeypatch)

    monkeypatch.delenv(missing_variable, raising=False)

    with pytest.raises(
        ValueError,
        match=missing_variable,
    ):
        load_settings()


@pytest.mark.parametrize(
    "invalid_value",
    ["maybe", "2", "invalid"],
)
def test_invalid_headless_value(monkeypatch, invalid_value):
    set_valid_environment(monkeypatch)

    monkeypatch.setenv("HEADLESS", invalid_value)

    with pytest.raises(ValueError, match="HEADLESS"):
        load_settings()


@pytest.mark.parametrize(
    "invalid_timeout",
    ["abc", "0", "-100"],
)
def test_invalid_action_timeout(monkeypatch, invalid_timeout):
    set_valid_environment(monkeypatch)

    monkeypatch.setenv("ACTION_TIMEOUT", invalid_timeout)

    with pytest.raises(ValueError, match="ACTION_TIMEOUT"):
        load_settings()


def test_headed_execution_can_be_configured(monkeypatch):
    set_valid_environment(monkeypatch)

    monkeypatch.setenv("HEADLESS", "false")

    settings = load_settings()

    assert settings.headless is False


def test_timeout_values_can_be_configured(monkeypatch):
    set_valid_environment(monkeypatch)

    monkeypatch.setenv("ACTION_TIMEOUT", "15000")
    monkeypatch.setenv("NAVIGATION_TIMEOUT", "45000")
    monkeypatch.setenv("ASSERTION_TIMEOUT", "8000")

    settings = load_settings()

    assert settings.action_timeout == 15000
    assert settings.navigation_timeout == 45000
    assert settings.assertion_timeout == 8000

@pytest.mark.parametrize(
    "invalid_url",
    [
        "ftp://example.com",
        "not-a-url",
        "https://",
    ],
)
def test_invalid_base_url(monkeypatch, invalid_url):
    set_valid_environment(monkeypatch)

    monkeypatch.setenv("BASE_URL", invalid_url)

    with pytest.raises(ValueError, match="BASE_URL"):
        load_settings()