# Author: Ali Raza - aliraza1628-del
# Unit Test - Offline decision for sensor nodes (ADR-0009: the clock is passed in)

from datetime import datetime, timedelta, timezone

from src.api.main import is_node_online

NOW = datetime(2026, 12, 9, 12, 0, 0, tzinfo=timezone.utc)
TIMEOUT_SECONDS = 30


def test_node_is_online_when_it_reported_just_now():
    # Arrange
    last_seen = NOW - timedelta(seconds=5)

    # Act
    online = is_node_online(last_seen, NOW, TIMEOUT_SECONDS)

    # Assert
    assert online is True


def test_node_is_online_when_last_report_is_exactly_at_timeout():
    # Arrange
    last_seen = NOW - timedelta(seconds=TIMEOUT_SECONDS)

    # Act
    online = is_node_online(last_seen, NOW, TIMEOUT_SECONDS)

    # Assert
    assert online is True


def test_node_is_offline_when_last_report_is_older_than_timeout():
    # Arrange
    last_seen = NOW - timedelta(seconds=TIMEOUT_SECONDS + 1)

    # Act
    online = is_node_online(last_seen, NOW, TIMEOUT_SECONDS)

    # Assert
    assert online is False


def test_timestamp_without_timezone_is_treated_as_utc():
    # Arrange
    last_seen = datetime(2026, 12, 9, 11, 59, 50)

    # Act
    online = is_node_online(last_seen, NOW, TIMEOUT_SECONDS)

    # Assert
    assert online is True
