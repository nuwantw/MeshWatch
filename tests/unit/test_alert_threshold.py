# Unit Test - Alert threshold rule (no HTTP, no file: readings are kept in memory)

import asyncio
from datetime import datetime, timezone

import pytest

import src.api.main as api
from src.api.main import SensorReading


def make_reading(temperature):
    return SensorReading(
        reading_id="r1",
        device_id="room-101",
        timestamp=datetime(2026, 12, 9, 12, 0, tzinfo=timezone.utc),
        temperature_c=temperature,
    )


@pytest.fixture(autouse=True)
def fixed_threshold(monkeypatch):
    monkeypatch.setenv("ALERT_TEMP_HIGH_C", "35")
    api.sensor_readings.clear()
    yield
    api.sensor_readings.clear()


def test_raises_alert_when_temperature_is_above_threshold():
    # Arrange
    api.sensor_readings.append(make_reading(36.0))

    # Act
    alerts = asyncio.run(api.get_alerts())

    # Assert
    assert [alert["sensor"] for alert in alerts] == ["temperature"]


def test_no_alert_when_temperature_is_exactly_at_threshold():
    # Arrange
    api.sensor_readings.append(make_reading(35.0))

    # Act
    alerts = asyncio.run(api.get_alerts())

    # Assert
    assert alerts == []


def test_no_alert_when_temperature_value_is_missing():
    # Arrange
    api.sensor_readings.append(make_reading(None))

    # Act
    alerts = asyncio.run(api.get_alerts())

    # Assert
    assert alerts == []
