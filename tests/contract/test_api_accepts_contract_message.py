# Author: Ali Raza - aliraza1628-del
# Contract Test - Consumer: the real ingestion endpoint accepts the contract message

import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

import src.api.main as api
from src.storage import JSONStore

CONTRACT_PATH = Path(__file__).resolve().parents[2] / "contracts" / "telemetry-v1.json"


@pytest.fixture
def client(monkeypatch, tmp_path):
    monkeypatch.setattr(api, "STORE", JSONStore(tmp_path / "contract.json"))
    api.sensor_readings.clear()
    yield TestClient(api.app)
    api.sensor_readings.clear()


def test_ingestion_endpoint_accepts_contract_message(client):
    # Arrange
    message = json.loads(CONTRACT_PATH.read_text(encoding="utf-8"))

    # Act
    response = client.post("/readings", json=message)

    # Assert
    assert response.status_code == 201


def test_ingestion_endpoint_keeps_all_contract_values(client):
    # Arrange
    message = json.loads(CONTRACT_PATH.read_text(encoding="utf-8"))

    # Act
    stored = client.post("/readings", json=message).json()

    # Assert
    assert {key: stored[key] for key in ("device_id", "temperature_c", "humidity_percent", "light_lux")} == {
        key: message[key] for key in ("device_id", "temperature_c", "humidity_percent", "light_lux")
    }
