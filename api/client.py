
from typing import Any

from playwright.sync_api import APIRequestContext, APIResponse


class APIClient:
    """Wrapper around Playwright's APIRequestContext."""

    def __init__(self, request_context: APIRequestContext) -> None:
        """Initialize the client with an API request context."""

        self.request = request_context

    def get(self, endpoint: str, **kwargs: Any) -> APIResponse:
        """Send a GET request to the specified endpoint."""

        return self.request.get(endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs: Any) -> APIResponse:
        """Send a POST request to the specified endpoint."""

        return self.request.post(endpoint, **kwargs)

    def patch(self, endpoint: str, **kwargs: Any) -> APIResponse:
        """Send a PATCH request to the specified endpoint."""

        return self.request.patch(endpoint, **kwargs)

    def delete(self, endpoint: str, **kwargs: Any) -> APIResponse:
        """Send a DELETE request to the specified endpoint."""

        return self.request.delete(endpoint, **kwargs)
