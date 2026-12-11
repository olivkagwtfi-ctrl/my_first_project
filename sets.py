numbers = {1.414, 12.5, 3.1415, 2.718, 9.8, 1.414, 1.1618, 1.324, 2.718, 1.324}
print(min(numbers) + max(numbers))

numbers = {10, 2, -0.5, -7, 82, 12, -4.23}
print(sum(numbers) / len(numbers))

numbers = {10, 2.5, 3, 42, 51, 10, -96}
total = 0
for i in numbers:
    total += i ** 2
print(total)

# Количество слов в тексте
text = input().lower()
for i in '.,;:-?!':
    text = text.replace(i, '')
words = text.split()
print(len(set(words)))

# Встречалось ли число раньше?
numbers = input().split()
seen = set()
for i in numbers:
    i = int(i)
    if i in seen:
        print('YES')
    else:
        print('NO')
        seen.add(i)
           



