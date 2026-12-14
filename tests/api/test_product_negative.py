import pytest


@pytest.mark.api
@pytest.mark.regression
def test_get_nonexistent_product(api_client):

    response = api_client.get("/products/999999")

    assert response.status == 404

    assert response.json()["detail"] == "Product not found"

@pytest.mark.api
@pytest.mark.parametrize(
    "payload",
    [
        {
            "price": 100.00,
        },
        {
            "name": "Missing price",
        },
    ],
)
def test_create_product_with_missing_fields(
    api_client,
    payload,
):

    response = api_client.post(
        "/products/",
        data=payload,
    )

    assert response.status == 422

@pytest.mark.api
@pytest.mark.parametrize(
    "price",
    [
        0,
        -10,
    ],
)
def test_create_product_with_invalid_price(
    api_client,
    price,
):

    response = api_client.post(
        "/products/",
        data={
            "name": "Invalid Price Product",
            "price": price,
        },
    )

    assert response.status == 422

@pytest.mark.api
def test_create_product_with_empty_name(api_client):

    response = api_client.post(
        "/products/",
        data={
            "name": "",
            "price": 100,
        },
    )

    assert response.status == 422

@pytest.mark.api
def test_create_product_with_malformed_json(api_client):

    response = api_client.post(
        "/products/",
        data='{"name": "Broken Product",',
        headers={
            "Content-Type": "application/json",
        },
    )

    assert response.status == 422

@pytest.mark.api
def test_update_nonexistent_product(api_client):

    response = api_client.patch(
        "/products/999999",
        data={
            "price": 100,
        },
    )

    assert response.status == 404

@pytest.mark.api
def test_delete_nonexistent_product(api_client):

    response = api_client.delete(
        "/products/999999"
    )

    assert response.status == 404