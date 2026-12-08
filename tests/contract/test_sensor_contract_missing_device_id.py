import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from src.api.main import SensorReading


def test_consumer_rejects_reading_without_device_id():
    contract_path = (
        Path(__file__).resolve().parents[2]
        / "contracts"
        / "telemetry-v1.json"
    )

    contract = json.loads(
        contract_path.read_text(encoding="utf-8")
    )

    invalid_reading = dict(contract)
    invalid_reading.pop("device_id")

    with pytest.raises(ValidationError):
        SensorReading(**invalid_reading)
