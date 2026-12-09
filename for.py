# Volchara is awesome 🐍
for _ in range(10):
    print('Volchara is awesome')

# Последовательность символов
for _ in range(6):
    print('AAA')
for _ in range(5):
    print('BBBB')
print('E')
for _ in range(9):
    print('TTTTT')
print('G')

# Повторяй за мной 1
phrase, count = input(), int(input())
for _  in range(count):
    print(phrase)

# Повторяй за мной 2
phrase = input()
for i in range(10):
    print(i, phrase)

# Квадрат числа
n = int(input())
for i in range(n + 1):
    print(f'Квадрат числа {i} равен {i * i}')

# Популяция 🦠
m, p, n = int(input()), int(input()), int(input())
pop = float(m)
for i in range(n):
    print(i + 1, pop)
    pop += pop * (p/100)

# Последовательность чисел 1
m, n = int(input()), int(input())
for i in range(m, n + 1):
    print(i)

# Таблица умножения
n = int(input())
for i in range(1, 11):
    print(f'{n} x {i} = {n * i}')

# Последовательность чисел 2
m, n = int(input()), int(input())
for i in range(m, n + 1):
    if i % 15 == 0 or i % 17 == 0 or i % 10 == 9:
        print (i)
