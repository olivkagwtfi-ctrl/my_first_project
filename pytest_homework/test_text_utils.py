from text_utils import is_palindrome

def test_palindrome_lowercase():
    assert is_palindrome('топот') is True

def test_palindrome_mixed_case():
    assert is_palindrome('Топот') is True

def test_not_palindrome():
    assert is_palindrome('python') is False

def test_palindrome_letter():
    assert is_palindrome('A') is True

