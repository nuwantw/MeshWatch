# Author: Nuwan Rathugamage - io25m018
# Contract Test - Sensor Reading Timestamp

import json
from pathlib import Path

import pytest
from pydantic import ValidationError


def test_consumer_rejects_reading_with_invalid_timestamp(monkeypatch, tmp_path):
    # Arrange
    contract_path = (
        Path(__file__).resolve().parents[2]
        / "contracts"
        / "telemetry-v1.json"
    )
    reading = json.loads(contract_path.read_text(encoding="utf-8"))
    reading["timestamp"] = "not-a-timestamp"
    monkeypatch.setenv("MESHWATCH_DATA_FILE", str(tmp_path / "timestamp_test.json"))

    from src.api.main import SensorReading

    # Act and Assert
    with pytest.raises(ValidationError, match="timestamp"):
        SensorReading(**reading)
