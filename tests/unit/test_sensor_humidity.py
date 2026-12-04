# Author: Nuwan Rathugamage - io25m018
# Unit Test - Sensor Humidity Generation

from datetime import datetime, timezone
from unittest.mock import patch

import pytest

from src.sensor_simulator import generate_reading


@pytest.mark.parametrize(
    ("choose_limit", "expected_humidity"),
    [(min, 30.0), (max, 80.0)],
    ids=["minimum", "maximum"],
)
def test_humidity_uses_expected_limits(monkeypatch, choose_limit, expected_humidity):
    # Arrange
    fixed_time = datetime(2026, 12, 4, tzinfo=timezone.utc)
    monkeypatch.setattr("src.sensor_simulator.random.uniform", choose_limit)

    with patch("src.sensor_simulator.datetime") as clock:
        clock.now.return_value = fixed_time

        # Act
        reading = generate_reading("test-node")

    # Assert
    assert reading["humidity_percent"] == expected_humidity
