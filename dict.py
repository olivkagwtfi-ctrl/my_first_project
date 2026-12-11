my_dict = {0.5: 'apple', 2: 'banana', -3.57: 'orange'}
print(min(my_dict) + max(my_dict))

users = [
{'name': 'Hank', 'phone': '124-3818', 'email': 'hank@gmail.com'},

{'name': 'Petr', 'phone': '555-1618', 'email': 'helga@mail.net'},

{'name': 'Sasha', 'phone': '449-3141', 'email': ''},

{'name': 'LJ', 'phone': '555-2718', 'email': 'lj@gmail.net'},

{

'name': 'Maria',

'phone': '12-129-3149',

'email': 'm.shark@yandex.ru',

'city': 'Pskov'

},

{'name': 'Fedor', 'phone': '+7445-341-0545', 'email': ''},

{

'name': 'Tony',

'phone': '242-449-3878',

'email': 'tony.ggg@mail.ru',

'birth_year': 1111

},
]
result = []
for user in users:
    if user['phone'][-1] == '8':
        result.append(user['name'])
result.sort()
print(*result)

users = [

{'name': 'Andrew', 'email': 'and@gmail.com'},

{'name': 'Tim', 'phone': '555-1618', 'email': 'tim-tim@yandex.ru'},

{'name': 'Olivia', 'phone': '449-3141', 'email': ''},

{'name': 'Vika', 'phone': '547-2123', 'email': 'Viko4ka@gmail.com'},

{'name': 'Kate', 'surname': 'Maltseva', 'city': 'Vologda'},

]
result = []
for user in users:
    if 'email' not in user or user['email'] == '':
        result.append(user['name'])
result.sort()
print(*result)

# Строковое представление
number = input()
nums = {
    '0': 'zero',
    '1': 'one',
    '2': 'two',
    '3': 'three',
    '4': 'four',
    '5': 'five',
    '6': 'six',
    '7': 'seven',
    '8': 'eight',
    '9': 'nine'
}
result = []
for num in number:
    result.append(nums[num])
print(' '.join(result))

# Информация об учебных курсах 🎓
courses = {
    'CS101': (3004, 'Хайнс', '8:00'),
    'CS102': (4501, 'Альварадо', '9:00'),
    'CS103': (6755, 'Рич', '10:00'),
    'NT110': (1244, 'Берк', '11:00'),
    'CM241': (1411, 'Ли', '13:00')
}
course_number = input()
info = courses[course_number]
print(f'{course_number}: {info[0]}, {info[1]}, {info[2]}')

# Набор сообщений 📩
keyboard = {
    '1': '.,?!:',
    '2': 'ABC',
    '3': 'DEF',
    '4': 'GHI',
    '5': 'JKL',
    '6': 'MNO',
    '7': 'PQRS',
    '8': 'TUV',
    '9': 'WXYZ',
    '0': ' '
}
message = input().upper()
for c in message:
    for key in keyboard:
        if c in keyboard[key]:
            print(key * (keyboard[key].find(c) + 1), end='')
            break

# Напишите программу, которая выводит словарь, где ключами являются числа от 1 до 15 
# (включительно), а значения представляют собой квадраты ключей.
dict1 = {}
for i in range(1, 16):
    dict1[i] = i ** 2
print(dict1)

dict1 = {'apple': 7, 'orange': 2, 'peach': 5}
dict2 = {'kiwi': 1, 'apple': 6, 'orange': 2}
dict3 = dict1.copy()
for key, value in dict2.items():
    dict3[key] = dict3.get(key, 0) + value
print(dict3)

text = 'Для торжества зла достаточно лишь бездействия хороших людей.'
dict1 = {}
for c in text:
    dict1[c] = dict1.get(c, 0) + 1
print(dict1)

text = 'coat pencil guy tree tree pause power sand apple song taxi tree coat coat pause pause'
words = text.split()
dict1 = {}
for c in words:
    dict1[c] = words.count(c)
max_count = max(dict1.values())
result = []
for key, value in dict1.items():
    if value == max_count:
        result.append(key)
print(min(result))

pets = [

('Барсик', 'Маша', 'Петрова', 17),

('Джек', 'Галина', 'Лагунова', 45),

('Муся', 'Александр', 'Каракулов', 28),

('Буся', 'Маша', 'Петрова', 17),

('Кира', 'Вова', 'Пухарев', 54),

]
pets_dict = {}
for pet in pets:
    pets_dict[pet[1:]] = pets_dict.get(pet[1:], [])  + [pet[0]]
print(pets_dict)

# Словарь программиста 📖
n = int(input())
dict_dev = {}
for _ in range(n):
    key, value = input().split(': ', 1)
    dict_dev[key.lower()] = value
m = int(input())
for _ in range(m):
    key1 = input().lower()
    if key1 in dict_dev:
        print(dict_dev[key1])
    else:
        print('Не найдено')

# Анаграммы: слова
word1, word2 = input(), input()
dic1 = {}
dic2 = {}
for c in word1:
    dic1[c] = dic1.get(c, 0) + 1
for ch in word2:
    dic2[ch] = dic2.get(ch, 0) + 1

if dic1 == dic2:
    print('YES')
else:
    print('NO')

# Анаграммы: предложения
text1, text2 = input().lower(), input().lower()
dic1 = {}
dic2 = {}
for symbol in ' .,!?:;-':
    text1 = text1.replace(symbol, '')
    text2 = text2.replace(symbol, '')
for c in text1:
    dic1[c] = dic1.get(c, 0) + 1
for ch in text2:
    dic2[ch] = dic2.get(ch, 0) + 1
print('YES' if dic1 == dic2 else 'NO')

# Словарь синонимов
n = int(input())
dict_synonim = {}
for _ in range(n):
    key, value = input().split()
    dict_synonim[key] = value
word = input()
for key, value in dict_synonim.items():
    if word == key:
        print(value)
        break
    elif word == value:
        print(key)
        break

# Страны и города 🌍
n = int(input())
country_dic = {}
for _ in range(n):
    country, *cities = input().split()
    country_dic[country] = cities
m = int(input())
for _ in range(m):
    city_name = input()
    for key, value in country_dic.items():
        if city_name in value:
            print(key)
            break

# Телефонная книга ☎️
n = int(input())
book = {}
for _ in range(n):
    tel, name = input().split()
    name = name.lower()
    book[name] = book.get(name, []) + [tel]
m = int(input())
for _ in range(m):
    name_req = input().lower()
    list1 = book.get(name_req, [])
    print(' '.join(list1) if list1 else 'абонент не найден')

# Секретное слово 🔐
word = input()
n = int(input())
dict1 = {}
for _ in range(n):
    letter, frequency = input().split(': ')
    dict1[int(frequency)] = letter
result = ''
for c in word:
    count_c = word.count(c)
    result += dict1[count_c] 
print(result)

months = {1: 'January', 2: 'February', 3: 'March', 4: 'April', 5: 'May', 6: 'June', 7: 'July', 8: 'August', 9: 'September', 10: 'October', 11: 'November', 12: 'December'}
result = {value : key for key, value in months.items()}
print(result)

numbers = [-3, 6, 4, 76, 2, -1, 2]
result = {i : numbers[i] ** 2 for i in range(len(numbers))}
print(result)

colors = {'b8': 'Grey', 'b9': None, 'a2': 'Green', 'a1': 'Black', 'c10': None, 'a6': 'Pink'}
result = {key : value for key, value in colors.items() if value is not None}
print(result)

favorite_numbers = {
'scarlett': 41, 'den': 22, 'viktor': 321, 'lera': 777, 'mahad': 4,
'manny': 4, 'ken': 8423, 'borya': 12
}
result = {key : value for key, value in favorite_numbers.items() if 9 < abs(value) < 100}
print(result)

s = '3:animal 4:house 8:tree 2:color 21:moon 31:fire 12:ship'
list_s = s.split()
result = {int(i.split(':')[0]): i.split(':')[1] for i in list_s}
print(result)

numbers = [24, 5, 17, 9, 28, 84, 62]
result = {i : [j for j in range(1, i + 1) if i % j == 0] for i in numbers}
print(result)

words = ['кошка', 'собака', 'мышь']
result = {i : [ord(c) for c in i] for i in words}
print(result)
        
letters = {4: 'К', 65: 'Щ', 12: 'П', 41: 'М', 36: 'У'}
remove_keys = [12, 65, 14, 37]
result = {key : value for key, value in letters.items() if key not in remove_keys}
print(result)

students = {'Сергей': (165, 62), 'Дима': (178, 61), 'Катя': (162, 62), 'Диана': (168, 69)}
result = {key : value for key, value in students.items() if value[0] > 167 and value[1] < 75}
print(result)

tuples = [(41, 52, 14), (12, 3, 4), (2, 77, 14), (-2, 4, -9)]
result = {i[0] : i[1:] for i in tuples}
print(result)

student_ids = ['X142', 'B065', 'X144']
student_grades = [88, 85, 62]
student_names = ['Nikita Karpov', 'Anna Chernova', 'Ruslan Magarov']
result = [{student_id: {name: grade}} for student_id, name, grade in zip(student_ids, student_names, student_grades)]
print(result)
