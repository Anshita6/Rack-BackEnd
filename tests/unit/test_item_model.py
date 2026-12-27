"""Unit tests for the Item model, without any HTTP requests."""

import pytest
from pydantic import ValidationError

from app.main import Item


def test_valid_item():
    """Valid values are stored as given."""
    item = Item(name="Pen", price=10.5)
    assert item.name == "Pen"
    assert item.price == 10.5


def test_numeric_string_price_is_converted():
    """A numeric string such as "10" is converted to a float."""
    item = Item.model_validate({"name": "Pen", "price": "10"})
    assert item.price == 10.0


@pytest.mark.parametrize(
    "data",
    [
        {},  # both fields missing
        {"name": "Pen"},  # price missing
        {"price": 10},  # name missing
        {"name": 123, "price": 10},  # name is not a string
        {"name": "Pen", "price": "abc"},  # price is not a number
        {"name": None, "price": 10},  # name is null
    ],
)
def test_invalid_item(data):
    """Missing or wrongly typed fields raise a validation error."""
    with pytest.raises(ValidationError):
        Item.model_validate(data)
