"""Integration tests for the /items endpoint."""

import pytest


def test_create_item(client, item_payload):
    """A valid item returns 201 and is echoed back."""
    response = client.post("/items", json=item_payload)
    assert response.status_code == 201
    assert response.json() == item_payload


def test_extra_fields_are_ignored(client, item_payload):
    """Fields not defined on the model are left out of the response."""
    response = client.post("/items", json={**item_payload, "color": "blue"})
    assert response.status_code == 201
    assert response.json() == item_payload


@pytest.mark.parametrize(
    "payload",
    [
        {},  # empty body
        {"name": "Pen"},  # price missing
        {"price": 10},  # name missing
        {"name": "Pen", "price": "abc"},  # price is not a number
    ],
)
def test_create_item_invalid(client, payload):
    """An invalid body is rejected with 422."""
    assert client.post("/items", json=payload).status_code == 422


def test_malformed_json(client):
    """A body that isn't valid JSON is rejected with 422."""
    response = client.post(
        "/items",
        content="{bad json",
        headers={"Content-Type": "application/json"},
    )
    assert response.status_code == 422


def test_get_items_not_allowed(client):
    """Only POST is defined on /items, so GET returns 405."""
    assert client.get("/items").status_code == 405
