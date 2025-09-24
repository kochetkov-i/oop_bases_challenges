"""
У нас есть класс Product, который подходит для многих продуктов, но не для еды.
В пищевом продукте нам нужно хранить еще срок годности, который будет влиять и на другие методы

Задания:
    1. Переопределите частично метод __init__ у FoodProduct так, чтобы там хранилось еще свойство expiration_date.
       Используйте super() для этого.
    2. Переопределите у FoodProduct полностью метод get_full_info, чтобы он возвращал еще и информацию о сроке годности
    3. Переопределите частично метод is_available у FoodProduct, чтобы там учитывался еще и срок годности. Если он
       меньше чем текущая дата - то is_available должен возвращать False. Используйте super() для этого.
    3. Создайте экземпляры каждого из двух классов и вызовите у них все доступные методы
"""
from datetime import datetime, timedelta
from itertools import product


class Product:
    def __init__(self, title: str, quantity: int) -> None:
        self.title = title
        self.quantity = quantity

    def get_full_info(self) -> str:
        return f'Product {self.title}, {self.quantity} in stock.'

    def is_available(self) -> bool:
        return self.quantity > 0


class FoodProduct(Product):
    def __init__(self, title: str, quantity: int, expiration_date: datetime) -> None:
        super().__init__(title, quantity)
        self.expiration_date = expiration_date

    def get_full_info(self) -> str:
        product_info = super().get_full_info()[:-1]
        return f'{product_info} with expiration date {self.expiration_date.date()}.'

    def is_available(self) -> bool:
        in_stock = super().is_available()
        return in_stock and self.expiration_date > datetime.now()

if __name__ == '__main__':
    pencil = Product(title='Pencil', quantity=10)
    print(pencil.get_full_info())
    print(pencil.is_available())

    pen = Product(title='Pen', quantity=0)
    print(pen.get_full_info())
    print(pen.is_available())

    apple = FoodProduct(title='apple', quantity=5, expiration_date=datetime.now() + timedelta(days=5))
    print(apple.get_full_info())
    print(apple.is_available())

    bad_orange = FoodProduct(title='orange', quantity=5, expiration_date=datetime.now() - timedelta(days=5))
    print(bad_orange.get_full_info())
    print(bad_orange.is_available())