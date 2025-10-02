"""

Задания:
    1. Создайте класс Developer, который будет наследоваться от класса ItDepartmentEmployee и класса SuperAdminMixin.
    2. Переопределите у класса Developer метод __init__ таким образом, чтобы он на вход принимал еще и язык программирования.
    3. Переопределите метод get_info у класса Developer таким образом, чтобы там выводился еще и язык программирования.
    4. Вызовите у экземпляра класса Developer все возможные методы.
"""


class Employee:
    def __init__(self, name: str, surname: str, age: int, salary: float) -> None:
        self.name = name
        self.surname = surname
        self.age = age
        self.salary = salary

    def get_info(self) -> str:
        return f'{self.name} with salary {self.salary}'


class ItDepartmentEmployee(Employee):
    def __init__(self, name: str, surname: str, age: int, salary: float) -> None:
        super().__init__(name, surname, age, salary)
        self.salary *= 2


class AdminMixin:
    def increase_salary(self, employee: Employee, amount: float) -> None:
        employee.salary += amount


class SuperAdminMixin(AdminMixin):
    def decrease_salary(self, employee: Employee, amount: float) -> None:
        employee.salary -= amount


class Developer(ItDepartmentEmployee, SuperAdminMixin):
    def __init__(self, name: str, surname: str, age: int, salary: float, code_lang: str) -> None:
        super().__init__(name, surname, age, salary)
        self.code_lang = code_lang

    def get_info(self) -> str:
        base_info = super().get_info()
        return f'{base_info} write code on {self.code_lang}'


if __name__ == '__main__':
    dev_master = Developer(
        name='John',
        surname='Doe',
        age=33,
        salary=1_000_000.00,
        code_lang='Python',
    )
    print(dev_master.get_info())

    dev_slave = ItDepartmentEmployee(
        name='Rob',
        surname='Looser',
        age=55,
        salary=300_000.00,
    )
    print(dev_slave.get_info())
    print('-' * 10)
    dev_master.increase_salary(employee=dev_slave, amount=100.00)
    print(dev_slave.get_info())
    print('-' * 10)
    dev_master.decrease_salary(employee=dev_slave, amount=1000.00)
    print(dev_slave.get_info())
