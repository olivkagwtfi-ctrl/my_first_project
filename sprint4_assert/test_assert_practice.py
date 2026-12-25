# Задача 1: Проверка на вхождение (in)

def get_supported_formats():
    return ["jpeg", "mp4"]

def test_supports_jpeg():
    assert "jpeg" in get_supported_formats()

# Задача 2: Проверка на «ложность» (not)

def find_errors(text):
    if text == "корректные данные":
        return []
    return ["некорректные данные"]

def test_no_errors_found():
    assert not find_errors("корректные данные")

# Задача 3: Чтение информативной ошибки

def calculate_price(base, discount):
    return base - discount

def test_price_calculation():
    assert calculate_price(100, 10) == 90

# Задача 4: Проверка сложного условия (and)

def get_score():
    return 75

def test_score_is_in_valid_range():
    assert 50 < get_score() < 100
    
# Задача 5: Сравнение словарей

def get_user_info():
    return {"id": 101, "name": "Alice", "status": "active"}

def test_user_data():
    assert get_user_info() == {
    "id": 101,
    "name": "Alice",
    "status": "active",
}
