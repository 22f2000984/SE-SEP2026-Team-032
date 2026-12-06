"""The API documentation page (/api/docs) and the file behind it."""
import yaml


def test_docs_page_loads_swagger_ui(client):
    response = client.get("/api/docs")
    assert response.status_code == 200
    assert b"swagger-ui" in response.data
    assert b"/api/swagger.yaml" in response.data


def test_swagger_file_is_served_and_valid(client):
    response = client.get("/api/swagger.yaml")
    assert response.status_code == 200
    description = yaml.safe_load(response.data)
    assert description["openapi"].startswith("3.")
    assert "/api/auth/login" in description["paths"]
