# Звёздный прямоугольник 1
def draw_box():
    print('*' * 10)
    for _ in range(12):
        print('*' + ' ' * 8 + '*')
    print('*' * 10)
draw_box()

# Звёздный треугольник 1
def draw_triangle():
    for i in range(1, 11):
        print('*' * i)
draw_triangle()

#ФИО
def print_fio(name, surname, patronymic):
    print(surname[0].upper(), name[0].upper(), patronymic[0].upper(), sep='')

name, surname, patronymic = input(), input(), input()
print_fio(name, surname, patronymic)

# Сумма цифр
def print_digit_sum(num):
    total = 0
    while num > 0:
        total += num % 10
        num //= 10
    print(total)

num = int(input())
print_digit_sum(num)

# Звёздный треугольник ⭐
def draw_triangle(fill, base):
    half = (base + 1) // 2
    for i in range(1, half):
        for j in range(i):
            print(fill, end='')
        print()
    for i in range(half, 0, -1):
        for j in range(i):
            print(fill, end='')
        print()

fill, base = input(), int(input())
draw_triangle(fill, base)

# В какое время созвон? 🕓🌶️
def print_perm_time_call(msc_time):
    hours, minutes = msc_time.split(':')
    hours = int(hours) + 2
    print(f'Созвон будет в {hours:02d}:{minutes}.')

msc_time = input()
print_perm_time_call(msc_time)

# Замена омоглифов
def replace_homoglyphs(text):
    homoglyphs = {
    'e': 'е', 'y': 'у', 'o': 'о', 'p': 'р', 'a': 'а',
    'ʍ': 'м', 'ʙ': 'в', 'Φ': 'Ф', 'k': 'к', 'x': 'х',
    'c': 'с', 'E': 'Е', 'T': 'Т', 'ȹ': 'ф', 'Ͷ': 'И',
    'ʜ': 'н', 'O': 'О', 'P': 'Р', 'A': 'А', 'H': 'Н',
    'K': 'К', 'Ƅ': 'ь', 'ͷ': 'и', 'ɯ': 'ш', 'X': 'Х',
    'C': 'С', 'B': 'В', 'M': 'М', 'π': 'п', '3': 'З',
    'Γ': 'Г', 'ʮ': 'ч',
}
    new_text = ''
    for c in text:
       new_text += homoglyphs.get(c, c)
    return new_text

# Индексы символов
def transform(text):
    dict_text = {}
    for i, value  in enumerate(text):
        dict_text.setdefault(value, set()).add(i)
    return dict_text

# Проверка доступа
def is_access_allowed(ip_address, mode, ip_access_lists):
    if mode == 1:
        if ip_address not in ip_access_lists['black list']:
            return 'ДА'
        else:
            return 'НЕТ'
    elif mode == 2:
        if ip_address in ip_access_lists['white list']:
            return 'ДА'
        else:
            return 'НЕТ'

# Строка запроса
def add_query_string(url, query):
    result = url + '?'
    params_list = []
    for key, value in query.items():
        params_list .append(key + '=' + str(value))
    return result + '&'.join(params_list)

# Список продуктов 🛒
def print_product_list(product_list):
    sample = {
    'яблоко': '🍎',
    'хлеб': '🍞',
    'конфеты': '🍬',
    'лимон': '🍋',
    'морковь': '🥕',
    'огурец': '🥒',
    'помидор': '🍅',
    'яйцо': '🥚',
    'чеснок': '🧄',
    'авокадо': '🥑',
    'спички': '🥢',
    'соль': '🧂',
    'филе говядины': '🥩',
    'киви': '🥝',
    'лук': '🧅',
    'сыр': '🧀',
}
    result = {}

    for product in product_list:
        product = sample.get(product, product)
        result[product] = result.get(product, 0) + 1

    for key, value in result.items():
        print(f'{key}: {value}')

# Собери слово
def scrabble(letters, word):
    word = word.lower()
    letters = letters.lower()
    for c in word:
        if c not in letters:
            return False
        letters = letters.replace(c, '', 1)
    return True

# Банк 🏦
balance = {}

def bank(operation, id, amount):

    if operation == 'top up':
        balance[id] = balance.get(id, 0) + amount
    elif operation == 'withdraw' or operation == 'pay':
        balance[id] = balance.get(id, 0) - amount
    elif operation == 'show balance':
        print(balance.get(id, 0))

# Конвертер километров
def convert_to_miles(km):
    return km * 0.6214

# Количество дней 🗓️
def get_days(month):
    months = {
    1: 31,
    2: 28,
    3: 31,
    4: 30,
    5: 31,
    6: 30,
    7: 31,
    8: 31,
    9: 30,
    10: 31,
    11: 30,
    12: 31
}
    return months[month]

# Делители 1
def get_factors(num):
    return [i for i in range(1, num + 1) if num % i == 0]

# Делители 2
def number_of_factors(num):
    return len(get_factors(num))

# Найти всех 👀
def find_all(target, symbol):
    return [i for i, c in enumerate(target) if c == symbol]

# Merge lists 1
def merge(list1, list2):
     return sorted(list1 + list2)

# Merge lists 2
def quick_merge(numbers, result):
    result.extend(int(num) for num in numbers)

result = []
n = int(input())
for _ in range(n):
    numbers = input().split()
    quick_merge(numbers, result)
result.sort()
print(*result)

def is_valid_triangle(side1, side2, side3):
   return (
        side1 + side2 > side3
        and side2 + side3 > side1
        and side1 + side3 > side2
   )

# Палиндром
def is_palindrome(text):
    text = text.lower()
    for c in ' ,.!?-':
        text = text.replace(c, '')
    return text == text[::-1]

print(is_palindrome('А роза упала на лапу Азора.'))
print(is_palindrome('Gabler Ruby - burrel bag!'))
print(is_palindrome('BEEGEEK'))


# Ровно в одном 1️⃣
def is_one_away(word1, word2):
    if len(word1) != len(word2):
        return False
    
    count = 0
    for c1, c2 in zip(word1, word2):
        if c1 != c2:
            count += 1
    return count == 1

# Змеиный регистр 🐍
def convert_to_python_case(text):

    result = ''
    for i, c in enumerate(text):
        if i != 0 and c.isupper():
            result += '_'
        result += c.lower()
    return result

# Is the Number Prime?
def is_prime(num):
    if num == 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

# Next Prime
def get_next_prime(num):
    num += 1
    while not is_prime(num):
        num += 1
    return num

# Good password 🌶️
def is_password_good(password):
    return (
        len(password) >= 8
        and any(map(str.isupper, password))
        and any(map(str.islower, password))
        and any(map(str.isdigit, password))
    )








