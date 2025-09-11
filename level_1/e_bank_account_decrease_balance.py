"""
Мы научились увеличивать баланс у банковского аккаунта, но иногда нам нужно и уменьшать его.

Задания:
    1. Возьмите итоговый класс из прошлого примера и добавьте ему метод, который уменьшает баланс.
       Если итоговое значение будет отрицательным, то нужно будет вызывать исключение ValueError.
    2. Создайте экземпляр класса и уменьшите баланс до положительного значения и распечатайте результат.
    3. Затем уменьшите баланс до отрицательного значения и посмотрите на результат
"""


class BankAccount:
    def __init__(self, owner_full_name: str, balance: float):
        self.owner_full_name = owner_full_name
        self.__balance = balance

    @property
    def get_balance(self):
        return self.__balance

    def __balance_operation_value_checker(self, value):
        if not isinstance(value, float) or value is None:
            raise ValueError('Неверный тип данных')
        if value < 0:
            raise ValueError('Изменение баланса с отрицательным числом не возможно')

    def increase_balance(self, income: float) -> None:
        self.__balance_operation_value_checker(income)
        self.__balance += income

    def decrease_balance(self, outcome: float) -> None:
        self.__balance_operation_value_checker(outcome)

        if outcome > self.__balance:
            raise ValueError('не достаточно средств на балансе')
        self.__balance -= outcome


if __name__ == '__main__':
    my_bank_account = BankAccount(
        owner_full_name='John Doe', balance=10000.0
    )
    print(my_bank_account.get_balance)
    my_bank_account.decrease_balance(outcome=19000.0)
    print(my_bank_account.get_balance)