# В столбик 1
s = input()
for i in range(0, len(s), 2):
    print(s[i])

# В столбик 2
s = input()
for i in range(len(s) - 1, -1, -1):
    print(s[i])

# ФИО
I, F, O = input(), input(), input()
print(F[0], I[0], O[0], sep='')

# Цифра 1
s = input()
total = 0
for c in s:
    total +=int(c)
print(total)

# Цифра 2
s = input()
for c in s:
    if c in '0123456789':
        print('Цифра')
        break
else:
    print('Цифр нет')

# Сколько раз?
s = input()
count1 = 0
count2 = 0
for c in s:
    if c == '+':
        count1 += 1
    elif c == '*':
        count2 += 1
print(f'Символ + встречается {count1} раз\nСимвол * встречается {count2} раз')

# Одинаковые соседи
s = input()
count = 0
for i in range(len(s) - 1):
    if s[i] == s[i + 1]:
        count += 1
print(count)

# Гласные и согласные 🔠
s = input().lower()
vowels_count = 0
consonants_count = 0
for c in s:
    if c in 'ауоыиэяюе':
        vowels_count += 1
    elif c in 'бвгджзйклмнпрстфхцчшщ':
        consonants_count += 1
print(f'Количество гласных букв равно {vowels_count}\nКоличество согласных букв равно {consonants_count}')

# Палиндром
s = input()
if s[::] == s[::-1]:
    print('YES')
else:
    print('NO')

# Делаем срезы 1
s = input()
print(len(s), s * 3, s[0], s[:3], s[-3:], s[::-1], s[1:-1], sep='\n')

# Делаем срезы 2
s = input()
print(s[2], s[-2], s[:5], s[:-2], s[::2], s[1::2], s[::-1], s[-1::-2], sep='\n')

# Заглавные буквы 🔠
s = input()
for i in range(len(s)):
    if i == 0 or s[i - 1] == ' ':
        if s[i] != s[i].upper():
            print('NO')
            break
else:
    print("YES")

# sWAP cASE 🔃
s = input()
print(s.swapcase())

# Хороший оттенок 👍
s = input().lower()
if 'хорош' in s:
    print('YES')
else:
    print('NO')

# Нижний регистр 🔽
s = input()
low_count = 0
for c in s:
    if c == c.lower() and c != c.upper():
        low_count += 1
print(low_count)

# Плохие комментарии 😈
comment_count = int(input())
for i in range(1, comment_count + 1):
    comment = input()
    if comment.isspace() or comment == '':
        print(f'{i}: COMMENT SHOULD BE DELETED')
    else:
        print(f'{i}: {comment}')


# Проверь никнейм 👩🌶️
nickname = input()
if (
    5 <= len(nickname) <= 15
    and nickname[0] == '@'
    and nickname[1:].isalnum()
    and nickname == nickname.lower()
):
    print('Correct')
else:
    print('Incorrect')

# Автомобильный номер 🚘🌶️
car_number = input()
if (
    len(car_number) in (9, 10)
    and car_number[0] in 'АВЕКМНОРСТУХ'
    and car_number[1:4].isdigit()
    and car_number[4] in 'АВЕКМНОРСТУХ'
    and car_number[5] in 'АВЕКМНОРСТУХ'
    and car_number[6] == '_'
    and car_number[7:].isdigit()
):
    print('YES')
else:
    print('NO')

# Курсы валют 💹
date, euro, yuan = input(), input(), input()

print(f'На {date}: 1€ = {euro}₽, 1¥ = {yuan}₽')

# Сумма кубов 🆚 Куб суммы
a, b = int(input()), int(input())
print(f'Для чисел {a} и {b}:')
print(f'  Сумма кубов: {a}**3 + {b}**3 = {a**3 + b**3}')
print(f'  Куб суммы: ({a} + {b})**3 = {(a + b)**3}')

# (Не) Активное похудение 🏃
day, weight = int(input()), float(input())
target = 100 - 0.2 * day
if weight <= target:
    print('Все идет по плану')
else:
    print('Что-то пошло не так')
print(f'#{day} ДЕНЬ: ТЕКУЩИЙ ВЕС = {weight} кг, ЦЕЛЬ по ВЕСУ = {target} кг')


