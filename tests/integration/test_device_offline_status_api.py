# Author: Ali Raza - aliraza1628-del
# Integration Test - Offline status through FastAPI and real JSONStore (#83)

from datetime import datetime, timedelta, timezone

import pytest
from fastapi.testclient import TestClient

import src.api.main as api
from src.storage import JSONStore


@pytest.fixture
def client(monkeypatch, tmp_path):
    # Real storage in a temporary file, so tests do not influence each other
    monkeypatch.setattr(api, "STORE", JSONStore(tmp_path / "status.json"))
    monkeypatch.setenv("MESHWATCH_STATUS_TIMEOUT", "30")
    api.status_readings.clear()
    yield TestClient(api.app)
    api.status_readings.clear()


def test_node_that_reported_long_ago_is_shown_offline(client):
    # Arrange
    old_time = datetime.now(timezone.utc) - timedelta(minutes=2)
    client.post("/devices/status", json={
        "device_id": "room-101", "online": True, "rssi": -60, "last_seen": old_time.isoformat(),
    })

    # Act
    response = client.get("/devices/status")

    # Assert
    assert response.json()[0]["online"] is False


def test_node_that_reported_just_now_is_shown_online(client):
    # Arrange
    client.post("/devices/status", json={"device_id": "room-102", "online": True, "rssi": -55})

    # Act
    response = client.get("/devices/status")

    # Assert
    assert response.json()[0]["online"] is True
