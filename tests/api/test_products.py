import pytest

pytestmark = pytest.mark.api

@pytest.mark.smoke
def test_create_product(product_factory):

    payload = {
        "name": "Test Laptop",
        "description": "Automation test product",
        "price": 999.99,
        "in_stock": True,
    }

    product = product_factory(payload)

    assert product["id"] > 0
    assert product["name"] == payload["name"]
    assert product["description"] == payload["description"]
    assert float(product["price"]) == payload["price"]
    assert product["in_stock"] is True


@pytest.mark.regression
def test_get_product(api_client, product_factory):

    product = product_factory({
        "name": "Read Test Product",
        "description": "Product read test",
        "price": 100.00,
        "in_stock": True,
    })

    product_id = product["id"]

    response = api_client.get(
        f"/products/{product_id}"
    )

    assert response.status == 200

    retrieved_product = response.json()

    assert retrieved_product["id"] == product_id
    assert retrieved_product["name"] == "Read Test Product"


@pytest.mark.regression
def test_list_products(api_client, product_factory):

    product = product_factory({
        "name": "List Test Product",
        "description": "Product list test",
        "price": 150.00,
        "in_stock": True,
    })

    response = api_client.get("/products/")

    assert response.status == 200

    products = response.json()

    assert isinstance(products, list)

    product_ids = [item["id"] for item in products]

    # Verify that the product created by this test appears in the list.
    assert product["id"] in product_ids


@pytest.mark.regression
def test_update_product(api_client, product_factory):

    product = product_factory({
        "name": "Original Product",
        "price": 50.00,
    })

    product_id = product["id"]

    update_response = api_client.patch(
        f"/products/{product_id}",
        data={
            "price": 75.00,
        },
    )

    assert update_response.status == 200

    updated_product = update_response.json()

    assert updated_product["id"] == product_id
    assert float(updated_product["price"]) == 75.00
    assert updated_product["name"] == "Original Product"


@pytest.mark.regression
def test_delete_product(api_client, product_factory):

    product = product_factory({
        "name": "Delete Test Product",
        "price": 25.00,
    })

    product_id = product["id"]

    delete_response = api_client.delete(
        f"/products/{product_id}"
    )

    assert delete_response.status == 204

    get_response = api_client.get(
        f"/products/{product_id}"
    )

    assert get_response.status == 404
