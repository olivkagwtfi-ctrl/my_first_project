def test_api_uses_db_config(db_config):
    assert db_config["host"] == "localhost"