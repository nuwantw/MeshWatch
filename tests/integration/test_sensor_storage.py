# Author: Besmir Bytyqi - io25m031
# Integration Test - Sensor Data Storage

from src.storage import JSONStore


def test_sensor_reading_is_saved_and_retrieved(tmp_path):
    # Arrange
    storage_path = tmp_path / "test_meshwatch.json"
    storage = JSONStore(storage_path)

    reading = {
        "reading_id": "test-reading-1",
        "device_id": "test-node",
        "timestamp": "2026-12-03T12:00:00+00:00",
        "temperature_c": 24.5,
        "humidity_percent": 50.0,
        "light_lux": 300.0,
    }

    # Act
    storage.put_reading(reading)
    reopened_storage = JSONStore(storage_path)
    retrieved_readings = reopened_storage.get_readings()

    # Assert
    assert retrieved_readings == [reading]