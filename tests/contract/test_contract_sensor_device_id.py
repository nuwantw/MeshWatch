# Contract Test - Required Sensor Device ID

import json
from pathlib import Path

import pytest
from pydantic import ValidationError


def test_consumer_rejects_sensor_message_without_device_id():
    # Arrange
    contract_path = (
        Path(__file__).resolve().parents[2]
        / "contracts"
        / "telemetry-v1.json"
    )
    reading = json.loads(contract_path.read_text(encoding="utf-8"))
    reading.pop("device_id")

    from src.api.main import SensorReading

    # Act and Assert
    with pytest.raises(ValidationError, match="device_id"):
        SensorReading(**reading)
