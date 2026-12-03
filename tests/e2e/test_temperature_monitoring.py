# Author: Besmir Bytyqi - io25m031
# End-to-End Test - Temperature Monitoring

import os
import socket
import subprocess
import sys
import time

import httpx

from src.sensor_simulator import generate_reading, send_reading


def test_temperature_monitoring_end_to_end(tmp_path):
    # Given - Start the local MeshWatch API
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]

    base_url = f"http://127.0.0.1:{port}"

    env = os.environ.copy()
    env["MESHWATCH_DATA_FILE"] = str(
        tmp_path / "e2e_test.json"
    )

    server = subprocess.Popen(
        [
            sys.executable, "-m", "uvicorn",
            "src.api.main:app",
            "--host", "127.0.0.1",
            "--port", str(port),
            "--lifespan", "off",
        ],
        env=env,
    )

    try:
        # Wait until the API is ready
        deadline = time.monotonic() + 15

        while time.monotonic() < deadline:
            try:
                response = httpx.get(
                    f"{base_url}/health", timeout=1
                )
                if response.status_code == 200:
                    break
            except httpx.RequestError:
                pass

            time.sleep(0.2)
        else:
            raise AssertionError("MeshWatch API did not start")

        # When - Generate and send a sensor reading
        reading = generate_reading("test-node")
        assert send_reading(base_url, reading)

        # Then - Retrieve the reading through the API
        response = httpx.get(
            f"{base_url}/readings",
            params={"sensor_type": "temperature"},
            timeout=3,
        )

        assert response.status_code == 200

        assert any(
            item["reading_id"] == reading["reading_id"]
            and item["temperature_c"] == reading["temperature_c"]
            for item in response.json()
        )

    finally:
        server.terminate()
        server.wait(timeout=10)