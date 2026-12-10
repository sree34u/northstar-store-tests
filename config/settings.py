import os
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlparse

from dotenv import load_dotenv

# Locate the project root (one directory above config/)
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load the local .env file.
# Existing environment variables take precedence.
load_dotenv(PROJECT_ROOT / ".env", override=False)

def get_required_env(name: str) -> str:
    """Retrieve a mandatory environment variable."""
    value = os.getenv(name)

    if value is None or not value.strip():
        raise ValueError(
            f"Required environment variable '{name}' is missing or empty. "
            f"Check your .env file or environment."
        )
    return value.strip()

def get_bool_env(name:str, default: bool) -> bool:
    """Parse a boolean environment variable."""
    value = os.getenv(name)

    if value is None:
        return default

    normalized = value.strip().lower()

    if normalized in {"true", "1", "yes", "on"}:
        return True

    if normalized in {"false", "0", "no", "off"}:
        return False

    raise ValueError(
        f"Invalid boolean value for '{name}': {value!r}. "
        "Use true/false, 1/0, yes/no, or on/off."
    )

def get_positive_int_env(name: str, default: int) -> int:
    """Parse a positive integer environment variable."""

    value = os.getenv(name)

    if value is None:
        return default

    try:
        parsed_value = int(value)
    except ValueError as exc:
        raise ValueError(
            f"Environment variable '{name}' must be an integer."
        ) from exc

    if parsed_value <= 0:
        raise ValueError(
            f"Environment variable '{name}' must be greater than zero."
        )

    return parsed_value


@dataclass(frozen=True)
class Settings:
    base_url: str

    sauce_username: str = field(repr=False)
    sauce_password: str = field(repr=False)

    headless: bool

    action_timeout: int = 10_000
    navigation_timeout: int = 30_000
    assertion_timeout: int = 6_000

def get_base_url() -> str:
    value = get_required_env("BASE_URL").rstrip("/")

    parsed = urlparse(value)

    if parsed.scheme not in {"http", "https"}:
        raise ValueError(
            "BASE_URL must use http or https."
        )

    if not parsed.netloc:
        raise ValueError(
            "BASE_URL must contain a valid hostname."
        )

    if parsed.query or parsed.fragment:
        raise ValueError(
            "BASE_URL must not contain query parameters or fragments."
        )

    return value + "/"

def load_settings() -> Settings:
    """Build and validate the application configuration."""

    return Settings(
        base_url=get_base_url(),

        sauce_username=get_required_env("SAUCE_USERNAME"),
        sauce_password=get_required_env("SAUCE_PASSWORD"),

        headless=get_bool_env("HEADLESS", True),

        action_timeout=get_positive_int_env(
            "ACTION_TIMEOUT",
            10_000,
        ),

        navigation_timeout=get_positive_int_env(
            "NAVIGATION_TIMEOUT",
            30_000,
        ),

        assertion_timeout=get_positive_int_env(
            "ASSERTION_TIMEOUT",
            6_000,
        ),
    )
