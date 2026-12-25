# Задача 5: Тестирование кода из другого «модуля»

from text_utils import reverse_string

def test_string_reversal():
    assert reverse_string("hello") == "olleh"
