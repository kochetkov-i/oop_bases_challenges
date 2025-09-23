"""
У нас есть класс Product, который содержит в себе информацию о продукте.
Еще у нас есть класс AlcoholProduct, но метод is_available для него не подходит, так как
алкоголь нельзя продавать с 5 утра до 11 вечера

Задания:
    1. Переопределите метод is_available в классе AlcoholProduct с использованием super()
    2. is_available у AlcoholProduct должен возвращать False если сейчас часы между 5 утра и 11 вечера.
       Для определения текущего часа можно использовать datetime.now().hour
    3. Создайте экземпляр класса AlcoholProduct и проверьте, можно ли сейчас продавать алкоголь.
"""
import dataclasses
from datetime import datetime


@dataclasses.dataclass(kw_only=True)
class Product:
    title: str
    price: float
    stock_quantity: int

    def get_discounted_price(self, discount_percentage) -> float:
        return self.price * (1 - discount_percentage / 100)

    @property
    def is_available(self) -> bool:
        return self.stock_quantity > 0


@dataclasses.dataclass(kw_only=True)
class AlcoholProduct(Product):
    @property
    def is_available(self) -> bool:
        now_hours = datetime.now().hour
        return super().is_available and 5 < now_hours < 23


if __name__ == '__main__':
    alc_product = AlcoholProduct(title='Вино', price=1000.0, stock_quantity=3)
    print(alc_product.is_available)
