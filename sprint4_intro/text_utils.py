# Задача 5: Тестирование кода из другого «модуля»
def reverse_string(text):
    result = ""
    for char in text:
        result = char + result
    return result
