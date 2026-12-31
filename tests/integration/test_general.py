"""Integration tests for the general endpoints and API docs."""


def test_root(client):
    """The root endpoint returns the welcome message."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, World!"}


def test_health(client):
    """The health endpoint reports an OK status."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_unknown_route(client):
    """A path that doesn't exist returns 404."""
    assert client.get("/missing").status_code == 404


def test_docs_available(client):
    """The Swagger UI page loads."""
    assert client.get("/docs").status_code == 200


def test_openapi_schema(client):
    """The OpenAPI schema has the app title and every endpoint."""
    schema = client.get("/openapi.json").json()
    assert schema["info"]["title"] == "FastAPI Project"
    # "<=" checks that these paths are a subset of the documented ones
    assert {"/", "/health", "/items"} <= set(schema["paths"])
