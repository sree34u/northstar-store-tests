import pytest

from api.client import APIClient
from api.config import load_api_settings

@pytest.fixture(scope="function")
def api_request_context(playwright):

    settings = load_api_settings()

    request_context = playwright.request.new_context(
        base_url=settings.base_url,
        timeout=settings.timeout,
        extra_http_headers=settings.headers,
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
