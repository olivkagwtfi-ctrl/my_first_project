def test_editor_role(current_user):
    assert current_user["role"] == "editor"