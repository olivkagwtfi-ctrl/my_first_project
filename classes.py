# 1. Прямоугольник 📐
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return (self.width + self.height) * 2

# 2. Счётчик 🔢
class Counter:
    def __init__(self, value = 0):
        self.value = value

    def increment(self):
        self.value += 1

    def reset(self):
        self.value = 0

    def get_value(self):
        return self.value

# 3. Банковский счёт 🏦
class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance < amount:
            return False
        self.balance -= amount
        return True
    
    def get_balance(self):
        return self.balance

# 4. Список задач ✅
class TodoList:
    def __init__(self):
        self.tasks_list = []

    def add_task(self, text):
        self.tasks_list.append(text)

    def remove_task(self, text):
        if text not in self.tasks_list:
            return False
        self.tasks_list.remove(text)
        return True

    def get_tasks(self):
        return self.tasks_list.copy()

# 5. Библиотека 📚
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def get_info(self):
        return f'{self.title} — {self.author}'
    

class Library:
    def __init__(self):
        self.list_books = []

    def add_book(self, book: Book):
        self.list_books.append(book)

    def find_by_author(self, author):
        return [book.title 
                for book in self.list_books 
                if book.author.lower() == author.lower()]

# 6. Магазин: разделяем обязанности 🛒
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class ShoppingCart:
    def __init__(self):
        self.cart = {}

    def add_product(self, product, quantity=1):
        self.cart[product] = self.cart.get(product, 0) + quantity

    def total(self):
        total = 0
        for product, quantity in self.cart.items():
            total += quantity * product.price
        return total

    def get_lines(self):
        result = []
        for product, quantity in self.cart.items():
            result.append(f'{product.name}: {product.price} x {quantity} = {product.price * quantity}')
        return result
    
def print_receipt(cart: ShoppingCart):
    for line in cart.get_lines():
        print(line)
    print(f'Итого: {cart.total()}')


# 1. Защищаем баланс 🔒    
class Wallet:
    def __init__(self):
        self._balance = 0

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            return False
        self._balance += amount
        return True

    def spend(self, amount):
        if amount <= 0 or self._balance < amount:
            return False
        self._balance -= amount
        return True

# 2. Сотрудник и менеджер 👩‍💼
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def get_payment(self):
        return self.salary
    
class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def get_payment(self):
        return super().get_payment() + self.bonus

# 3. Голоса животных 🐈🐕
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return 'Неизвестный звук'

class Cat(Animal):
    def speak(self):
        return 'Мяу'

class Dog(Animal):
    def speak(self):
        return 'Гав'

def collect_voices(animals):
    return[f'{animal.name}: {animal.speak()}' for animal in animals]

# 4. Площади фигур 📐
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        return self.side** 2

def total_area(shapes):
    total = 0
    for shape in shapes:
        total += shape.area()
    return total

# 5. Общий интерфейс без наследования 🔔
class EmailNotifier:
    def send(self, message):
        return f'Email: {message}'

class SmsNotifier:
    def send(self, message):
        return f'SMS: {message}'

def notify_all(notifiers, message):
    return [notifier.send(message) for notifier in notifiers]

# 6. Заказ и доставка 🚚🌶️

class Pickup:
    def calculate(self, subtotal):
       return 0

class CourierDelivery:
    def calculate(self, subtotal):
        return 200 if subtotal < 1000 else 0

class Order:
    def __init__(self, delivery):
        self.delivery = delivery
        self.price_list = []

    def add_item(self, price):
        self.price_list.append(price)

    def subtotal(self):
        return sum(self.price_list)

    def total(self):
        subtotal = self.subtotal()
        if subtotal == 0:
            return 0
        return subtotal + self.delivery.calculate(subtotal)

    def set_delivery(self, delivery):
        self.delivery = delivery

# 7. Добавляем новый способ доставки 🧩
class FixedDelivery:
    def __init__(self, fee):
        self.fee = fee

    def calculate(self, subtotal):
        return self.fee


        
