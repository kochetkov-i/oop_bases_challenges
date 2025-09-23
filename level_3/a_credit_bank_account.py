"""
У нас есть класс кредитного банковского аккаунта со свойствами: полное имя владельца и баланс.

Задания:
    1. Нужно вынести методы, которые не относится непосредственно к кредитам в отдельны класс BankAccount.
    2. CreditAccount нужно отнаследовать от BankAccount.
    3. Создать экземпляр класс BankAccount и вызвать у него каждый из возможных методов.
    4. Создать экземпляр класс CreditAccount и вызвать у него каждый из возможных методов.
"""
from decimal import Decimal


class BankAccount:
    def __init__(self, owner_full_name: str, balance: Decimal):
        self.owner_full_name = owner_full_name
        self.balance = balance

    def __str__(self):
        return f'BankAccount owner {self.owner_full_name} has balance {self.balance}'

    def increase_balance(self, amount: Decimal) -> None:
        self.balance += amount

    def decrease_balance(self, amount: Decimal) -> None:
        self.balance -= amount


class CreditAccount(BankAccount):

    def is_eligible_for_credit(self) -> bool:
        return self.balance > 1000


if __name__ == '__main__':
    bank_account = BankAccount(owner_full_name='John Doe', balance=Decimal(1000.0))
    print(bank_account)
    bank_account.increase_balance(Decimal(100))
    print(bank_account)
    bank_account.decrease_balance(Decimal(300))
    print(bank_account)

    credit_account = CreditAccount(owner_full_name='Jane Doe', balance=Decimal('1242.67'))
    print(credit_account)
    credit_account.increase_balance(Decimal('8.33'))
    print(credit_account)
    print(f'is_eligible_for_credit: {credit_account.is_eligible_for_credit()}')
    credit_account.decrease_balance(Decimal(1000))
    print(credit_account)
    print(f'is_eligible_for_credit: {credit_account.is_eligible_for_credit()}')
