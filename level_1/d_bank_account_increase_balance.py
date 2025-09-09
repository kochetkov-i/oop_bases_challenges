"""
У нас есть класс банковского аккаунта со свойствами: полное имя владельца и баланс, но не реализован
метод, который увеличивает баланс.

Задания:
    1. Допишите логику в метод increase_balance, который должен увеличивать баланс банковского счета на значение income.
    2. Создайте экземпляр класса банковского счета и распечатайте баланс.
    3. Увеличьте баланс счета у экземпляра класса с помощью метода increase_balance и снова распечатайте текущий баланс.
"""


class BankAccount:
    def __init__(self, owner_full_name: str, balance: float):
        self.owner_full_name = owner_full_name
        self.__balance = balance

    @property
    def get_balance(self):
        return self.__balance

    def increase_balance(self, income: float) -> None:
        if not isinstance(income, float) or income is None:
            raise ValueError('Неверный тип данных')
        if income < 0:
            raise ValueError('Увеличение баланса с отрицательным числом не возможно')
        self.__balance += income


if __name__ == '__main__':
    my_bank_account = BankAccount(
        owner_full_name='John Doe', balance=10000.0
    )
    print(my_bank_account.get_balance)
    my_bank_account.increase_balance(income=10000.0)
    print(my_bank_account.get_balance)
