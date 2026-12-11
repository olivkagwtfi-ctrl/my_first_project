# Список чисел
n = int(input())
print(list(range(1, n + 1)))

# Список букв
n = int(input())
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
print(alphabet[:n])

primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
print(primes[17])
print(primes[-1])

numbers = [12.5, 3.1415, 2.718, 9.8, 1.414, 1.1618, 1.324]
print(min(numbers) + max(numbers))

evens = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
print(sum(evens)/len(evens))

# Алфавит
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
result = []
for i in range(len(alphabet)):
    result.append(alphabet[i] * (i + 1))
print(result)

# Все сразу 1
numbers = [2, 6, 3, 14, 10, 4, 11, 16, 12, 5, 4, 16, 1, 0, 8, 16, 10, 10, 8, 5, 1, 11, 10, 10, 12, 0, 0, 6, 14, 8, 2, 12, 14, 5, 6, 12, 1, 2, 10, 14, 9, 1, 15, 1, 2, 14, 16, 6, 7, 5]

print(len(numbers))
print(numbers[-1])
print(numbers[::-1])
if 5 in numbers and 17 in numbers:
    print('YES')
else:
    print('NO')
print(numbers[1:-1])

# Список делителей
n = int(input())
divisors = []
for i in range(1, n + 1):
    if n % i == 0:
        divisors.append(i)
print(divisors)

numbers = [1, 78, 23, -65, 99, 9089, 34, -32, 0, -67, 1, 11, 111]
total = 0
for i in numbers:
    total += i ** 2
print(total)

# Negatives, Zeros and Positives
n = int(input())
negatives = []
zeros = []
positives = []
for _ in range(n):
    num = int(input())
    if num < 0:
        negatives.append(num)
    elif num == 0:
        zeros.append(num)
    else:
        positives.append(num)
print(*(negatives + zeros + positives), sep='\n')

# Без дубликатов
n = int(input())
unique = []
for _ in range(n):
    word = input()
    if word not in unique:
        unique.append(word)
print(*unique, sep='\n')

# Построчный вывод
text = input()
result = text.split()
print(*result, sep='\n')

# Инициалы
fio = input().split()
print(f'{fio[0][0]}.{fio[1][0]}.{fio[2][0]}.')

# Windows OS
path = input().split('\\')
print(*path, sep='\n')

# Корректный ip-адрес
ip = input().split('.')
for i in range(len(ip)):
    ip[i] = int(ip[i])
    if ip[i] < 0 or ip[i] > 255:
        print('НЕТ')
        break
else:
    print('ДА')

# Добавь разделитель
text, separator = input(), input()
print(separator.join(text))

# Количество совпадающих пар
num = input().split()
for i in range(len(num)):
    num[i] = int(num[i])
count = 0
for i in range(len(num)):
    for j in range(i + 1, len(num)):
        if num[i] == num[j]:
            count += 1
print(count)

# Количество артиклей
text = input().lower().split()
artickles_a_cnt = text.count('a')
artickles_an_cnt = text.count('an')
artickles_the_cnt = text.count('the')
print(f'Общее количество артиклей: {artickles_a_cnt + artickles_an_cnt + artickles_the_cnt}')

# Всё сразу 2 🌶️
numbers = [8, 9, 10, 11]
numbers[1] =  17
numbers.extend([4, 5, 6])
del numbers[0]
numbers *= 2
numbers.insert(3, 25)
print(numbers)

# Взлом Братства Стали
n = int(input()[1:])
for i in range(n):
    code = input()
    if '#' in code:
        code = code[:code.index('#')]
    while len(code) > 0 and code[-1].isspace():
        code = code[:-1]
    print(code)
    
# Переставить min и max 🌶️
numbers = input().split()
for i in range(len(numbers)):
    numbers[i] = int(numbers[i])
minimum = min(numbers)
maximum = max(numbers)
min_index = numbers.index(minimum)
max_index = numbers.index(maximum)
numbers[min_index] = maximum
numbers[max_index] = minimum
print(*numbers)

# Сортировка чисел
numbers = input().split()
for i in range(len(numbers)):
    numbers[i] = int(numbers[i])
numbers.sort()
print(*numbers)
numbers.sort(reverse=True)
print(*numbers)

keywords = ['False', 'True', 'None', 'and', 'with', 'as', 'assert', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'try', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'while', 'yield']
new_keywords = [i[1:] for i in keywords]
print(new_keywords)

new_keywords1 = [i for i in keywords if len(i) >= 5]
print(new_keywords1)

palindromes = [i for i in range(100, 1001) if str(i) == str(i)[::-1]]
print(palindromes)