# Unit Test - Invalid Temperature Value

import pytest
from pydantic import ValidationError

from src.api.main import SensorReading


def test_sensor_reading_rejects_non_numeric_temperature():
    # Arrange
    reading = {
        "device_id": "test-node",
        "timestamp": "2026-12-03T12:00:00+00:00",
        "temperature_c": "not-a-temperature",
    }

    # Act and Assert
    with pytest.raises(ValidationError, match="temperature_c"):
        SensorReading(**reading)
