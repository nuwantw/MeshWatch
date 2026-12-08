# Integration Test - Sensor Data Retrieval through FastAPI

from datetime import datetime

import pytest
from fastapi.testclient import TestClient

import src.api.main as api
from src.storage import JSONStore


@pytest.fixture(autouse=True)
def clear_api_state():
    api.sensor_readings.clear()
    api.status_readings.clear()
    yield
    api.sensor_readings.clear()
    api.status_readings.clear()


def test_saved_sensor_reading_is_retrieved_through_fastapi(monkeypatch, tmp_path):
    # Arrange
    isolated_store = JSONStore(tmp_path / "meshwatch.json")
    monkeypatch.setattr(api, "STORE", isolated_store)
    client = TestClient(api.app)
    reading = {
        "reading_id": "integration-reading-1",
        "device_id": "test-node",
        "timestamp": "2026-12-03T12:00:00+00:00",
        "temperature_c": 24.5,
    }

    # Act
    save_response = client.post("/readings", json=reading)
    retrieve_response = client.get("/readings")

    # Assert
    assert save_response.status_code == 201
    assert retrieve_response.status_code == 200

    retrieved_readings = retrieve_response.json()
    assert len(retrieved_readings) == 1

    retrieved = retrieved_readings[0]
    assert retrieved["reading_id"] == reading["reading_id"]
    assert retrieved["device_id"] == reading["device_id"]
    assert retrieved["temperature_c"] == reading["temperature_c"]
    assert datetime.fromisoformat(retrieved["timestamp"]) == datetime.fromisoformat(
        reading["timestamp"]
    )
