"""Shared pytest fixtures.

pytest loads this file automatically, so tests can use these
fixtures without importing them.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():
    """Provide a test client that calls the app without a real server."""
    # The context manager runs the app's startup and shutdown events
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def item_payload() -> dict:
    """Provide a valid request body for creating an item."""
    return {"name": "Pen", "price": 10.5}
