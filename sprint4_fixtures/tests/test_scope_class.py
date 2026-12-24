import pytest


@pytest.fixture(scope='class')
def api_client():
    print("SETUP api_client")
    return "live_client"


class TestAPI:
    def test_client_is_live(self, api_client):
        assert api_client == "live_client"

    def test_client_name(self, api_client):
        assert "client" in api_client