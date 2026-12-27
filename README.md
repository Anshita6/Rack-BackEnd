# Rack-BackEnd

Multimodal Multi-Agent Retail Shelf Optimization

## Clone the Repository

You need [Git](https://git-scm.com/downloads) and [uv](https://docs.astral.sh/uv/getting-started/installation/) installed.

```bash
git clone https://github.com/NarwhalsOrg/Rack-BackEnd.git
cd Rack-BackEnd
uv sync
```

`uv sync` creates the virtual environment and installs the dependencies.

## Linting and Formatting

This project uses [Ruff](https://docs.astral.sh/ruff/).

Check for problems without changing any files:

```bash
uv run ruff check .
uv run ruff format --check .
```

Fix problems and format the code:

```bash
uv run ruff check . --fix
uv run ruff format .
```

## Testing

Tests are written with [pytest](https://docs.pytest.org/).

```text
tests/
├── conftest.py      # shared fixtures
├── unit/            # tests for individual models and functions
└── integration/     # tests for API endpoints
```

Run all tests:

```bash
uv run pytest
```

Run with detailed output:

```bash
uv run pytest -v
```

Run one group of tests:

```bash
uv run pytest tests/unit
uv run pytest tests/integration
```

Run a single test:

```bash
uv run pytest tests/integration/test_items.py::test_create_item
```
