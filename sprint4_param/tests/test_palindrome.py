import pytest


def is_palindrome(word):
    text = word.lower()
    return text == text[::-1]


@pytest.mark.parametrize(
    "word, expected",
    [
        ("level", True), 
        ("stepik", False), 
        ("Noon", True)
    ],
)
def test_is_palindrome(word, expected):
    assert is_palindrome(word) == expected