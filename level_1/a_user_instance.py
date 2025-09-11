"""
Задания:
    1. Создайте экземпляр класса юзера, наполнив любыми данными.
    2. Распечатайте информацию о нем в таком виде: Информация о пользователе: имя, юзернэйм, возраст, телефон.
"""


class User:
    def __init__(self, name: str, username: str, age: int, phone: str):
        self.name = name
        self.username = username
        self.age = age
        self.phone = phone

    def get_user_info(self) -> str:
        return (f'Информация о пользователе:\n'
                f'имя:{self.name},\nюзернэйм:{self.username},\nвозраст:{self.age},\nтелефон:{self.phone}.')


if __name__ == '__main__':
    my_user = User(
        name='John',
        username='John Doe',
        age=33,
        phone='+79008887766'
    )
    print(my_user.get_user_info())
