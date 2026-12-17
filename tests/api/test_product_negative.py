import pytest

@pytest.mark.api
@pytest.mark.regression
def test_get_nonexistent_product(api_client):
    response = api_client.get("/products/999999")
    assert response.status == 404
    assert response.json()["detail"] == "Product not found"

@pytest.mark.api
@pytest.mark.parametrize("payload", [{"price": 100.00, }, {"name": "Missing price", }, ], )
def test_create_product_with_missing_fields(api_client, payload, ):
    response = api_client.post("/products/", data=payload,)
    assert response.status == 422

@pytest.mark.api
@pytest.mark.parametrize("price", [0, -10, ], )
def test_create_product_with_invalid_price(api_client, price, ):
    response = api_client.post("/products/", data={"name": "Invalid Price Product", "price": price,},)
    assert response.status == 422

@pytest.mark.api
def test_create_product_with_empty_name(api_client):
    response = api_client.post("/products/", data={"name": "","price": 100,},)
    assert response.status == 422

@pytest.mark.api
def test_create_product_with_malformed_json(api_client):
    response = api_client.post("/products/",data='{"name": "Broken Product",',headers={"Content-Type": "application/json",},)
    assert response.status == 422

@pytest.mark.api
def test_update_nonexistent_product(api_client):
    response = api_client.patch("/products/999999", data={"price": 100,},)
    assert response.status == 404

@pytest.mark.api
def test_delete_nonexistent_product(api_client):
    response = api_client.delete("/products/999999")
    assert response.status == 404

@pytest.mark.api
@pytest.mark.regression
@pytest.mark.parametrize("field", ["name", "price", "in_stock", ])
def test_update_product_with_null_values(api_client, product_factory, field, ):
    product = product_factory()
    response = api_client.patch( f"/products/{product['id']}", data={field: None,},)
    assert response.status == 422

@pytest.mark.api
def test_get_product_with_invalid_id(api_client):
    response = api_client.get("/products/abc")
    assert response.status == 422

@pytest.mark.api
def test_create_product_with_excessive_name_length(api_client):
    response = api_client.post("/products/", data={"name": "A" * 151, "price": 100,},)
    assert response.status == 422

@pytest.mark.api
def test_create_product_with_excessive_price_precision(api_client):
    response = api_client.post("/products/", data={"name": "Precision Test Product", "price": 100.123,},)
    assert response.status == 422