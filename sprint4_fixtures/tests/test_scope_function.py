import pytest


call_log = []


@pytest.fixture
def transaction_data():
    call_log.append(1)
    print("Созданий:", len(call_log))
    return {"id": 123}


def test_one(transaction_data):
    assert transaction_data["id"] == 123


def test_two(transaction_data):
    assert "id" in transaction_data