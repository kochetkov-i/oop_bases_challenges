"""
У любого продукта есть такие свойства: название, описание, цена, вес

Задания:
    1. Создайте класс продукта.
    2. Создайте экземпляр этого продукта и наполинте своими данными.
    3. Распечатайте о нем иформацию в таком виде: Информация о продукте: название, описание, цена, вес
"""


class Product:
    """
    price - в копейках/центах
    weight - в граммах
    """

    def __init__(self, name: str, description: str, price: int, weight: int):
        self.name = name
        self.description = description
        self.price = price
        self.weight = weight

    @property
    def get_price_rub(self):
        return self.price / 100

    def get_product_info(self):
        return (f'Информация о продукте:\n'
                f'название: {self.name},\nописание: {self.description},\n'
                f'цена: {self.get_price_rub},\nвес: {self.weight}')


if __name__ == '__main__':
    my_product = Product(
        name='Learn Python',
        description='Programming Training Course',
        price=5000000,
        weight=0
    )
    print(my_product.get_product_info())
