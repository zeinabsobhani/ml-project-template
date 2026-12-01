"""Integration tests: anything that touches disk, a service, a container or a model.

Every project repo keeps at least one of these. In the real projects this is where you
start a FastAPI app with TestClient and post a real sample, or round-trip a model
through the registry. Run with `uv run pytest -m integration`.
"""

from pathlib import Path

import pytest

from ml_project_template import load_json, save_json


@pytest.mark.integration
def test_json_round_trip_through_the_filesystem(tmp_path: Path) -> None:
    payload = {"model": "baseline", "metrics": {"auroc": 0.93, "latency_ms_p95": 41.2}}
    target = tmp_path / "runs" / "baseline" / "metrics.json"

    save_json(payload, target)

    assert target.exists()
    assert load_json(target) == payload
