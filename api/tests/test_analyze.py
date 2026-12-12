"""Tests for the /analyze endpoint."""

from __future__ import annotations

import csv
import io
from pathlib import Path

import numpy as np
import pytest
from fastapi.testclient import TestClient

from main import app
from routers.analyze import parse_light_curve_file

client = TestClient(app)


def test_missing_values_do_not_shift_time_and_flux() -> None:
    """Keep the original sample pairs when either measurement is missing."""
    csv_bytes = b"time,flux\n1,10\n2,\n3,30\n,40\n5,50\n"
    data = parse_light_curve_file(csv_bytes, "curve.csv")
    np.testing.assert_array_equal(data["time"], [1, 3, 5])
    np.testing.assert_array_equal(data["flux"], [10, 30, 50])


def _make_light_curve_csv(*, has_transit: bool) -> bytes:
    generator = np.random.default_rng(12 if has_transit else 21)
    time = np.linspace(0.0, 12.0, 1200)
    flux = np.ones_like(time)
    flux += generator.normal(0.0, 4e-4, size=time.size)

    if has_transit:
        period = 2.5
        duration = 0.12
        depth = 0.0025
        phase = 0.3
        indices = np.mod(time - phase, period) < duration
        flux[indices] -= depth

    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["time", "flux"])
    writer.writerows(zip(time, flux, strict=False))
    return buffer.getvalue().encode("utf-8")


def test_analyze_endpoint_returns_prediction(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    uploads = tmp_path / "storage" / "uploads"
    uploads.mkdir(parents=True)
    csv_bytes = _make_light_curve_csv(has_transit=True)
    response = client.post(
        "/analyze/",
        files={"file": ("sample.csv", csv_bytes, "text/csv")},
    )

    assert response.status_code == 200
    assert not list(uploads.iterdir())
    payload = response.json()

    assert "analysis_id" in payload
    assert "result" in payload
    assert "metrics" in payload
    assert "plots" in payload

    result = payload["result"]
    assert isinstance(result["confidence"], float)
    assert 0.0 <= result["confidence"] <= 100.0
    assert isinstance(result["reasons"], list)
    assert result["reasons"]

    metrics = payload["metrics"]
    assert "data_points" in metrics
    assert metrics["data_points"] == 1200
    assert "model_version" in metrics
    assert "feature_vector" in metrics

    plots = payload["plots"]
    assert "light_curve" in plots
    assert plots["light_curve"].startswith("data:image/png;base64,")


def test_analyze_endpoint_rejects_invalid_extension() -> None:
    response = client.post(
        "/analyze/",
        files={"file": ("sample.txt", b"", "text/plain")},
    )
    assert response.status_code == 400
