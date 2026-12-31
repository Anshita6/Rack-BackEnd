"""Entry point of the FastAPI application.

Defines the app, its data model and its HTTP endpoints.

Run locally with:
    uv run fastapi dev app/main.py
"""

from fastapi import FastAPI
from pydantic import BaseModel

from app.core.config import settings

# The title and version appear on the auto-generated docs page (/docs)
app = FastAPI(title=settings.app_name, version=settings.app_version)


class Item(BaseModel):
    """An item, used for both the request and the response body.

    Attributes:
        name: Name of the item.
        price: Price of the item. No range limit is enforced.
    """

    name: str
    price: float


@app.get("/")
def read_root() -> dict[str, str]:
    """Return a welcome message."""
    return {"message": "Hello, World!"}


@app.get("/health")
def health() -> dict[str, str]:
    """Report that the service is up.

    Useful for monitoring tools and container health checks.
    """
    return {"status": "ok"}


@app.post("/items", status_code=201)
def create_item(item: Item) -> Item:
    """Accept an item and return it.

    FastAPI validates the request body first and responds with 422
    if it is invalid. The item is not saved anywhere yet.
    """
    return item
