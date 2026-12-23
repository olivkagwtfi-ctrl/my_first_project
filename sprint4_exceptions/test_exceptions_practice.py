import pytest

def divide(a, b):
    return a / b

def get_user_by_id(user_id):
    if type(user_id) != int:
        raise TypeError("ID должен быть целым числом")
    users = {1: "Alice"}
    if user_id not in users:
        raise ValueError("Пользователь не найден")
    return users[user_id]

def set_new_password(password):
    if len(password) < 8:
        raise ValueError("Пароль слишком короткий")
    return True

# тесты

def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

def test_user_not_found():
    with pytest.raises(ValueError):
        get_user_by_id(999)

def test_user_found_successfully():
    assert get_user_by_id(1) == "Alice"

def test_password_too_short_message():
    with pytest.raises(ValueError) as excinfo:
        set_new_password("abc")
    assert "Пароль слишком короткий" in str(excinfo.value)

def test_pop_from_empty_list():
    with pytest.raises(IndexError):
        [].pop()