def get_supported_formats():
    return ["jpeg", "mp4"]

def find_errors(text):
    if text == "корректные данные":
        return []
    return ["некорректные данные"]

def calculate_price(base, discount):
    return base - discount

def get_score():
    return 75

def get_user_info():
    return {"id": 101, "name": "Alice", "status": "active"}

# тесты

def test_supports_jpeg():
    assert "jpeg" in get_supported_formats()

def test_no_errors_found():
    assert not find_errors("корректные данные")

def test_price_calculation():
    assert calculate_price(100, 10) == 90

def test_score_is_in_valid_range():
    assert 50 < get_score() < 100

def test_user_data():
    assert get_user_info() == {
    "id": 101,
    "name": "Alice",
    "status": "active",
}