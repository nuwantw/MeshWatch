# Author: Nuwan Rathugamage - io25m018
# Integration Test - Device Status Storage

from src.storage import JSONStore


def test_updated_device_status_replaces_previous_status(tmp_path):
    # Arrange
    storage_path = tmp_path / "device_status.json"
    storage = JSONStore(storage_path)
    initial_status = {
        "device_id": "test-node",
        "online": True,
        "rssi": -60,
        "last_seen": "2026-12-04T10:00:00+00:00",
    }
    updated_status = {
        "device_id": "test-node",
        "online": False,
        "rssi": -80,
        "last_seen": "2026-12-04T10:01:00+00:00",
    }
    storage.put_status(initial_status)

    # Act
    storage.put_status(updated_status)
    reopened_storage = JSONStore(storage_path)
    retrieved_statuses = reopened_storage.get_statuses()

    # Assert
    assert retrieved_statuses == [updated_status]
