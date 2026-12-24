import pytest


@pytest.fixture
def default_user_data():
    return {"username": "guest", "is_active": False}


def test_default_user_is_inactive(default_user_data):
    assert default_user_data["username"] == "guest"
    assert default_user_data["is_active"] is False