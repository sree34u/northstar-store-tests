import pytest

from api.client import APIClient
from api.config import (
    API_BASE_URL,
    API_HEADERS,
    API_TIMEOUT,
)

@pytest.fixture(scope="function")
def api_request_context(playwright):

    request_context = playwright.request.new_context(
        base_url=API_BASE_URL,
        timeout=API_TIMEOUT,
        extra_http_headers=API_HEADERS,
    )

    yield request_context

    request_context.dispose()

@pytest.fixture(scope="function")
def api_client(api_request_context):

    return APIClient(
        api_request_context
    )

@pytest.fixture
def product_factory(api_client):

    created_product_ids = []

    def create_product(payload=None):

        if payload is None:
            payload = {
                "name": "Fixture Product",
                "description": "Created by test fixture",
                "price": 100.00,
                "in_stock": True,
            }

        response = api_client.post(
            "/products/",
            data=payload,
        )

        assert response.status == 201

        assert response.headers["content-type"].startswith(
            "application/json"
        )

        product = response.json()

        created_product_ids.append(product["id"])

        return product

    yield create_product

    # Clean up through the API rather than accessing the database.
    for product_id in reversed(created_product_ids):

        response = api_client.delete(
            f"/products/{product_id}"
        )

        # 404 is acceptable if a test already deleted the product.
        assert response.status in (204, 404)

@pytest.fixture(autouse=True)
def configure_page_timeouts():
    """Override the root UI fixture for API tests."""
    pass