from src.storage import JSONStore


def test_multiple_sensor_readings_are_saved(tmp_path):
    storage_path = tmp_path / "test_multiple_readings.json"
    storage = JSONStore(storage_path)

    first_reading = {
        "reading_id": "reading-001",
        "device_id": "node-1",
        "temperature_c": 22.5,
    }

    second_reading = {
        "reading_id": "reading-002",
        "device_id": "node-2",
        "temperature_c": 25.0,
    }

    saved_count = storage.put_readings([first_reading, second_reading])

    reopened_storage = JSONStore(storage_path)

    assert saved_count == 2
    assert reopened_storage.get_readings() == [
        first_reading,
        second_reading,
    ]
