import pytest


@pytest.fixture(scope='session')
def lab_database():
    yield {"status": "connected"}
    print("Closing database connection...")


def test_database_status(lab_database):
    assert lab_database["status"] == "connected"


def test_database_has_status(lab_database):
    assert "status" in lab_database