import pytest


@pytest.mark.api
@pytest.mark.smoke
def test_health_endpoint_returns_success(api_client):

    response = api_client.get("/health")

    assert response.status == 200

    assert response.headers["content-type"].startswith(
        "application/json"
    )

    assert response.json() == {
        "status": "healthy",
        "service": "northstar-api",
    }