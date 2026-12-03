# Author: Besmir Bytyqi - io25m031
# Contract Test - Sensor Data Format

import json
from pathlib import Path
from datetime import datetime

from src.sensor_simulator import generate_reading


def test_sensor_data_matches_contract(monkeypatch, tmp_path):
    # Arrange
    contract_path = (
        Path(__file__).resolve().parents[2]
        / "contracts"
        / "telemetry-v1.json"
    )

    contract = json.loads(
        contract_path.read_text(encoding="utf-8")
    )

    monkeypatch.setenv(
        "MESHWATCH_DATA_FILE",
        str(tmp_path / "contract_test.json")
    )

    from src.api.main import SensorReading

    # Act
    reading = generate_reading("test-node")
    parsed = SensorReading(**contract)

    # Assert - Provider
    assert all(
        field in reading
        and isinstance(reading[field], type(value))
        for field, value in contract.items()
    )

    # Assert - Consumer
    expected = dict(contract)
    expected["timestamp"] = datetime.fromisoformat(
        contract["timestamp"]
    )

    assert parsed.model_dump() == expected