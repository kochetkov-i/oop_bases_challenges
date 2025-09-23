from math import trunc
from typing import Self
"""
У нас есть класс UserManager, который содержит в себе спискок юзернэймов пользователей и может расширять этот список.

Задания:
    1. Создайте класс AdminManager, который будет наследником UserManager.
       У него должен быть свой уникальный метод ban_username, который по переданному в него юзернэйму будет удалять
       юзернэйм из списка. Если такого юзернэйма в списке нет - должно печататься сообщение: "Такого пользователя не существует."
    2. Создайте класс SuperAdminManager, который будет наследником AdminManager.
       У него должен быть свой уникальный метод ban_all_users, который будет удалять все юзернэймы из списка.
    3. Создайте экземпляры каждого из трех классов и у каждого экземпляра вызовите все возможные методы.
"""

class UserManager:
    def __init__(self) -> None:
        self.usernames = []

    def add_user(self, username: str) -> Self:
        self.usernames.append(username)
        return self

    def get_users(self) -> list[str]:
        return self.usernames


class AdminManager(UserManager):
    def ban_username(self, username: str) -> bool:
        if username not in self.usernames:
            print("Такого пользователя не существует.")
            return False
        self.usernames.remove(username)
        return True

class SuperAdminManager(AdminManager):
    def ban_all_users(self) -> None:
        self.usernames.clear()


if __name__ == '__main__':
    user_manager = UserManager().add_user('John')
    print(user_manager.get_users())

    admin_manager = AdminManager().add_user('John').add_user('Jane')
    print(admin_manager.get_users())
    ban_result = admin_manager.ban_username('Jack')
    if ban_result:
        print(ban_result)
    admin_manager.ban_username('Jane')
    print(admin_manager.get_users())

    super_admin_manager = SuperAdminManager().add_user('Jane').add_user('John').add_user('Dave')
    print(super_admin_manager.get_users())
    ban_result = super_admin_manager.ban_username('Jack')
    if ban_result:
        print(ban_result)
    super_admin_manager.ban_username('Jane')
    print(super_admin_manager.get_users())
    super_admin_manager.ban_all_users()
    print(super_admin_manager.get_users())
