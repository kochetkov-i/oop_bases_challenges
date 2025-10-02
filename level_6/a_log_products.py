"""
У нас есть различные типы классы для различных типов продуктов. Но мы ничего не знаем о том что происходит, когда мы вызываем
эти методы, хотелось бы простейшего логирования

Задания:
    1. Создайте класс PrintLoggerMixin и метод log у него, который будет принтить переданное в него сообщение.
    2. Используйте этот миксин, чтобы залогировать все методы у PremiumProduct и DiscountedProduct.
       Добавьте миксин и используйте новый метод во всех методах основных классов.
    3. Вызовите у экземпляров PremiumProduct и DiscountedProduct все возможные методы и убедитесь, что вызовы логируются.
"""
class PrintLoggerMixin:
    def log(self, message: str) -> None:
        print(message)


class Product(PrintLoggerMixin):
    def __init__(self, title: str, price: float) -> None:
        self.title = title
        self.price = price

    def get_info(self) -> str:
        self.log(f'{type(self)} get_info method called')
        return f'Product {self.title} with price {self.price}'


class PremiumProduct(Product):
    def increase_price(self) -> None:
        self.price *= 1.2
        self.log(f'New PremiumProduct price {self.price}')

    def get_info(self) -> str:
        base_info = super().get_info()
        return f'{base_info} (Premium)'


class DiscountedProduct(Product):
    def decrease_price(self) -> None:
        self.price /= 1.2
        self.log(f'New DiscountedProduct price {self.price}')

    def get_info(self) -> str:
        base_info = super().get_info()
        return f'{base_info} (Discounted)'


if __name__ == '__main__':
    premium_product = PremiumProduct(title='Cucumber', price=100.12)
    premium_product.get_info()
    premium_product.increase_price()
    print('-'*10)
    discounted_product = DiscountedProduct(title='Apple', price=88.12)
    discounted_product.get_info()
    discounted_product.decrease_price()
    print('-'*10)
    usual_product = Product(title='Potato', price=188.12)
    usual_product.get_info()
