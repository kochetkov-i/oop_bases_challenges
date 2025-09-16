""""
У нас есть функции для работы с пользователем, но хочется работать с ним через класс.

Задания:
    1. Создайте класс User и перенесите всю логику работы с пользователем туда.
"""
from dataclasses import dataclass


def make_username_capitalized(username: str):
    return username.capitalize()


def generate_short_user_description(username: str, user_id: int, name: str):
    return f'User with id {user_id} has {username} username and {name} name'


@dataclass(frozen=True, kw_only=True, slots=True)
class User:
    user_id: int
    username: str
    name: str

    @property
    def generate_short_user_description(self) -> str:
        return f'User with id {self.user_id} has {self.username} username and {self.name} name'

    @property
    def make_username_capitalized(self) -> str:
        return self.username.capitalize()
