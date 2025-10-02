"""
Банк позволяет уходить в минус по счету, чтобы клиенты не оказывались в без денег в самый неподходящий момент

Задания:
    1. Напишите логику метода decrease_balance таким образом, чтобы можно было уменьшать баланс, но чтобы он не становился
       меньше чем значение в атрибуте класса min_balance. Если он будет меньше - вызывайте исключение ValueError
    2. Создайте экземпляр класса BankAccount, вызовите у него метод decrease_balance и убедитесь, что баланс уменьшается
       и если он уменьшается больше чем можно, то вызывается исключение
"""


class BankAccount:
    min_balance = -100

    def __init__(self, owner: str, balance: float) -> None:
        self.owner = owner
        self.balance = balance

    def decrease_balance(self, amount: float) -> None:
        new_balance_value = self.balance - amount
        if new_balance_value < self.min_balance:
            raise ValueError(f'Result amount {new_balance_value} is less than {self.min_balance}')

        self.balance = new_balance_value


if __name__ == '__main__':
    my_account = BankAccount(owner='John Doe', balance=50.00)
    for amount in [20.00, 30.00, 50.00, 50.00, 1.00]:
        my_account.decrease_balance(amount)
        print(my_account.balance)
        print('-' * 10)
