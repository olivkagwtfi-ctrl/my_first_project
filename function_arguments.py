# Создание матрицы
def matrix(n=1, m=None, value=0):
    if m is None:
        m = n
    matrix_result =  []
    for _ in range(n):
        matrix_row = []
        for _ in range(m):
            matrix_row.append(value)
        matrix_result.append(matrix_row)
    return matrix_result      

# Количество аргументов
def count_args(*args):
    return len(args)

# Сумма квадратов
def sq_sum(*args):
    return sum(num**2 for num in args)

# Среднее арифметическое
def mean(*args):
    result = [num for num in args if type(num) == int or type(num) == float]
    return sum(result) / len(result) if result else 0

# Приветствие
def greet(*args):
    return f"Hello, {' and '.join(args)}!"

# Список продуктов
def print_products(*args):
    products = [product for product in args if type(product) == str and product]

    if products:
        for number, product in enumerate(products, 1):
            print(f'{number}) {product}')
    else:
        print('Нет продуктов')

print_products('хлеб', 'молоко', 'сыр')

# Именованные аргументы
def info_kwargs(**kwargs):
    for key, value in sorted(kwargs.items()):
        print(f'{key}: {value}')
info_kwargs(name='Тимур', age=25, city='Москва')










