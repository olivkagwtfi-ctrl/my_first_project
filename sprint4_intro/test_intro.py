def to_lowercase(text):
    return text.lower()

def is_negative(number):
    return number > 0

def test_example():
    pass

def test_addition():
    assert 5 + 5 == 10

def test_string_conversion():
    assert to_lowercase("PyTest Is Awesome!") == "pytest is awesome!"

def test_find_the_bug():
    assert is_negative(-10) is True