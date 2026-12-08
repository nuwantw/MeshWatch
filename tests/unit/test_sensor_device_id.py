from src.sensor_simulator import generate_reading


def test_generate_reading_uses_provided_device_id():
    device_id = "my-test-device"

    reading = generate_reading(device_id)

    assert reading["device_id"] == device_id
