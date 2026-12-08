# До КОНЦА 1
word = input()
while word != 'КОНЕЦ':
    print(word)
    word = input()    

# До КОНЦА 2
word = input()
while word != 'КОНЕЦ' and word != 'конец':
    print(word)
    word = input()   

# Количество членов
word = input()
count = 0
while word != 'стоп' and word != 'хватит' and word != 'достаточно':
    count += 1
    word = input()  
print(count) 

# Пока делимся
num = int(input())

while num % 7 == 0:
    print(num)
    num = int(input())

# Сумма чисел
num = int(input())
total = 0
while num >= 0:
    total += num
    num = int(input()) 
print(total) 

# Количество пятёрок 5️⃣
grade = int(input())
count = 0
while 1 <= grade <= 5:
    if grade == 5:
        count += 1
    grade = int(input())
print(count) 

# Первый никнейм 👉
nickname = input()
while '_' in nickname:
    nickname = input()
print(nickname)

# Ведьмаку заплатите чеканной монетой 💰
price = int(input())
count = 0
while price >= 25:
    price -= 25
    count += 1
while price >= 10:
    price -= 10
    count += 1
while price >= 5:
    price -= 5
    count += 1
while price >= 1:
    price -= 1
    count += 1
print(count)

# Наименьший делитель
n = int(input())
for i in range(2, n + 1):
    if n % i == 0:
        print(i)
        break

# Следуй правилам 📋
num = int(input())
for i in range(1, num + 1):
    if 5 <= i <= 9 or 17 <= i <= 37 or 78 <= i <= 87:
        continue
    print(i)

# Таблица-1
n = int(input())
for _ in range(n):
    for _ in range(3):
        print(n, end=' ')
    print()

# Таблица-2
n = int(input())
for i in range(1, n + 1):
    for _ in range(5):
        print(i, end=' ')
    print()

# Таблица-3
n = int(input())
for i in range(1, n + 1):
    for j in range(1, 10):
        print(f'{i} + {j} = {i + j}')
    if i != n:
        print()
   
# Численный треугольник 1
n = int(input())
for i in range(1, n + 1):
    for _ in range(i):
        print(i, end='')
    print()

# Звёздный треугольник 🌟🌶️
n = int(input())
half = (n + 1) // 2
for i in range(1, half):
    for _ in range(i):
        print('*', end='')
    print()
for i in range(half, 0, -1):
    for _ in range(i):
        print('*', end='')
    print()

# Делители-1
n = int(input())
for i in range(1, n + 1):
    print(i, end='')
    for j in range(1, i + 1):
        if i % j == 0:
            print('+', end='')
    print()

# Численный треугольник 2
n = int(input())
number = 1
for i in range(1, n + 1):
    for _ in range(i):
        print(number, end=' ')
        number += 1
    print()

# Подставь и узнаешь 💡🌶️
n, m = int(input()), int(input())
flag = True
for a in range(1, n):
    for b in range(1, n):
        for c in range(1, n):
            if a + 3 * b + 2 * c == m:
                print(f'{a} + 3×{b} + 2×{c} = {m}')
                Flag = False
if flag:
    print('При заданных n и m решений не существует.')
