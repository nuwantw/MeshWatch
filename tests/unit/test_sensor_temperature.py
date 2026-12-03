# Author: Besmir Bytyqi - io25m031
# Unit Test - Sensor Temperature Generation

from datetime import datetime, timezone
from unittest.mock import patch

from src.sensor_simulator import generate_reading


def test_temperature_is_within_expected_range():
    # Arrange
    device_id = "test-node"
    fixed_time = datetime(2026, 12, 3, tzinfo=timezone.utc)

    # Act
    with patch("src.sensor_simulator.datetime") as clock:
        clock.now.return_value = fixed_time
        reading = generate_reading(device_id)

    # Assert
    assert 15 <= reading["temperature_c"] <= 35