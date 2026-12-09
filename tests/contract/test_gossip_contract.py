# Contract Test - Gossip between nodes uses the shared telemetry contract

import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

import src.api.main as api
from src.storage import JSONStore

CONTRACT_PATH = Path(__file__).resolve().parents[2] / "contracts" / "telemetry-v1.json"


@pytest.fixture
def client(monkeypatch, tmp_path):
    monkeypatch.setattr(api, "STORE", JSONStore(tmp_path / "gossip.json"))
    api.sensor_readings.clear()
    yield TestClient(api.app)
    api.sensor_readings.clear()


def test_receiving_node_accepts_contract_message_via_gossip(client):
    # Arrange
    message = json.loads(CONTRACT_PATH.read_text(encoding="utf-8"))

    # Act
    response = client.post("/gossip/readings", json=[message])

    # Assert
    assert response.json()["accepted"] == 1


def test_sending_node_exposes_all_contract_fields(client):
    # Arrange
    message = json.loads(CONTRACT_PATH.read_text(encoding="utf-8"))
    client.post("/gossip/readings", json=[message])

    # Act
    exposed = client.get("/gossip/readings").json()[0]

    # Assert
    assert set(message) <= set(exposed)
