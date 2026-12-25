"""Shared pytest configuration.

Tests are marked by the folder they live in (ADR-0009), so test files don't
need to repeat the marker:

    tests/unit/         -> @pytest.mark.unit
    tests/integration/  -> @pytest.mark.integration

Run one kind with `uv run pytest -m unit` or `uv run pytest -m integration`.
"""

from pathlib import Path

import pytest

_TESTS_ROOT = Path(__file__).parent
_MARKERS_BY_FOLDER = {
    "unit": pytest.mark.unit,
    "integration": pytest.mark.integration,
}


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    for item in items:
        folder = item.path.relative_to(_TESTS_ROOT).parts[0]
        marker = _MARKERS_BY_FOLDER.get(folder)
        if marker is None:
            msg = f"{item.nodeid}: tests must live in tests/unit/ or tests/integration/"
            raise pytest.UsageError(msg)
        item.add_marker(marker)
