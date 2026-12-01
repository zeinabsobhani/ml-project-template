"""Small, fully typed example module so the tooling has something to check.

Replace it with real code on day one of the project; keep the style:
type hints everywhere, docstrings on public functions, no I/O hidden in helpers.
"""

from __future__ import annotations

import json
import math
from collections.abc import Sequence
from pathlib import Path
from typing import Any


def zscore(values: Sequence[float]) -> list[float]:
    """Standardize values to zero mean and unit variance.

    A constant input (zero variance) returns all zeros instead of dividing by zero.
    """
    if not values:
        return []
    n = len(values)
    mean = sum(values) / n
    var = sum((v - mean) ** 2 for v in values) / n
    if var == 0.0:
        return [0.0] * n
    std = math.sqrt(var)
    return [(v - mean) / std for v in values]


def save_json(obj: dict[str, Any], path: Path) -> None:
    """Write a dict as pretty-printed JSON, creating parent folders as needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def load_json(path: Path) -> dict[str, Any]:
    """Read a JSON object written by `save_json`."""
    data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return data
