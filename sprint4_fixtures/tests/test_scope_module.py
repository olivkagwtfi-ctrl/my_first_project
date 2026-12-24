import pytest


@pytest.fixture(scope='module')
def config_data():
    print ("SETUP config_data")
    return {"env": "test"}

def test_environment(config_data):
    assert config_data["env"] == "test"


def test_environment_exists(config_data):
    assert "env" in config_data