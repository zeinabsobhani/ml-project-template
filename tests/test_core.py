"""Unit tests: fast, no filesystem, no network. Run with `uv run pytest -m "not integration"`."""

import math

import pytest

from ml_project_template import zscore


def test_zscore_has_zero_mean_and_unit_variance() -> None:
    out = zscore([1.0, 2.0, 3.0, 4.0])
    assert math.isclose(sum(out) / len(out), 0.0, abs_tol=1e-12)
    var = sum(v * v for v in out) / len(out)
    assert math.isclose(var, 1.0, rel_tol=1e-12)


@pytest.mark.parametrize("values", [[], [5.0], [2.0, 2.0, 2.0]])
def test_zscore_degenerate_inputs_return_zeros(values: list[float]) -> None:
    assert zscore(values) == [0.0] * len(values)
