import pytest

event_log = []


@pytest.fixture
def event_tracker():
    event_log.append("SETUP")
    yield "test_running"
    event_log.append("TEARDOWN")
    print(event_log)


def test_tracker_value(event_tracker):
    assert event_tracker == "test_running"
    assert event_log == ["SETUP"]
