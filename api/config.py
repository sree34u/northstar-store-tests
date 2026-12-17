import os
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlparse

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env", override=False)

def get_api_base_url() -> str:
    """Retrieve and validate the API base URL."""

    value = os.getenv(
        "API_BASE_URL",
        "http://127.0.0.1:8000",
    ).strip().rstrip("/")

    parsed = urlparse(value)

    if parsed.scheme not in {"http", "https"}:
        raise ValueError(
            "API_BASE_URL must use http or https."
        )

    if not parsed.netloc or not parsed.hostname:
        raise ValueError(
            "API_BASE_URL must contain a valid hostname."
        )

    if parsed.query or parsed.fragment:
        raise ValueError(
            "API_BASE_URL must not contain query parameters or fragments."
        )

    return value


def get_api_timeout() -> int:
    """Retrieve and validate the API timeout in milliseconds."""

    value = os.getenv("API_TIMEOUT")

    if value is None:
        return 10_000

    try:
        timeout = int(value.strip())
    except ValueError as exc:
        raise ValueError(
            "API_TIMEOUT must be an integer."
        ) from exc

    if timeout <= 0:
        raise ValueError(
            "API_TIMEOUT must be greater than zero."
        )

    return timeout


@dataclass(frozen=True)
class APISettings:
    """Validated configuration for API tests."""

    base_url: str
    timeout: int
    headers: dict[str, str] = field(
        default_factory=lambda: {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }
    )


def load_api_settings() -> APISettings:
    """Load and validate API configuration from environment variables."""

    return APISettings(
        base_url=get_api_base_url(),
        timeout=get_api_timeout(),
    )
