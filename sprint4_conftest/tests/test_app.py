def test_check_version(app_instance):
    assert app_instance["version"] == "1.0"