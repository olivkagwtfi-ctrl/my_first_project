def get_initial_data():
    return {"id": 1, "items": ["book", "pen"]}

def test_initial_data():
    assert get_initial_data() == {"id": 1, "items": ["book", "pen"]}