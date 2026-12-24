import pytest


SESSIONS = []


@pytest.fixture
def active_session():
    session = "training_session"
    SESSIONS.append(session)
    yield session
    SESSIONS.remove(session)


def test_session_name(active_session):
    assert SESSIONS == [active_session]
    assert active_session == "training_session"


def test_session_count(active_session):
    assert SESSIONS == [active_session]
    assert len(SESSIONS) == 1