import pytest


call_log = []

@pytest.fixture(scope='session')
def db_connection():
    call_log.append(1)
    print("Созданий:", len(call_log))
    return "connection_string"


def test_users(db_connection):
    assert db_connection == "connection_string"


def test_products(db_connection):
    assert "connection" in db_connection