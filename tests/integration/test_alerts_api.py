# Integration Test - Alerts through FastAPI and the real JSONStore (temporary file)

import pytest
from fastapi.testclient import TestClient

import src.api.main as api
from src.storage import JSONStore


@pytest.fixture
def client(monkeypatch, tmp_path):
    monkeypatch.setattr(api, "STORE", JSONStore(tmp_path / "alerts.json"))
    monkeypatch.setenv("ALERT_TEMP_HIGH_C", "35")
    api.sensor_readings.clear()
    yield TestClient(api.app)
    api.sensor_readings.clear()


def test_hot_reading_sent_to_api_appears_in_alerts(client):
    # Arrange
    client.post("/readings", json={
        "reading_id": "hot-1", "device_id": "room-101",
        "timestamp": "2026-12-09T12:00:00+00:00", "temperature_c": 40.0,
    })

    # Act
    alerts = client.get("/alerts").json()

    # Assert
    assert [(alert["device_id"], alert["value"]) for alert in alerts] == [("room-101", 40.0)]


def test_normal_reading_sent_to_api_creates_no_alert(client):
    # Arrange
    client.post("/readings", json={
        "reading_id": "ok-1", "device_id": "room-102",
        "timestamp": "2026-12-09T12:00:00+00:00", "temperature_c": 22.0,
    })

    # Act
    alerts = client.get("/alerts").json()

    # Assert
    assert alerts == []
