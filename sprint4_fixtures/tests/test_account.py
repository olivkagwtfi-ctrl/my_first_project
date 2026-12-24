import pytest

@pytest.fixture
def user_account():
    return {"name": "test_user", "balance": 100}

def test_account_balance(user_account):
    assert user_account["balance"] == 100