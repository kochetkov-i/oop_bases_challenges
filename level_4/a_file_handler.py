"""
У нас есть класс FileHandler, который может считывать файлы, но не всегда в удобном для нас виде.
Поэтому мы создали два его наследника: CSVHandler и JSONHandler

Задания:
    1. Переопределите метод read у CSVHandler и JSONHandler
    2. Метод read у JSONHandler должен возвращать словарь. Для этого используйте модуль встроенный модуль json
    3. Метод read у CSVHandler должен возвращать список словарей. Для этого используйте модуль встроенный модуль csv
    4. Создайте экземпляры каждого из трех классов.
       С помощью экземпляра FileHandler прочитайте и распечатайте содержимое файла text.txt
       С помощью экземпляра JSONHandler прочитайте и распечатайте содержимое файла recipes.json
       С помощью экземпляра CSVHandler прочитайте и распечатайте содержимое файла user_info.csv

"""
import csv
import json


class FileHandler:
    def __init__(self, filename: str) -> None:
        self.filename = filename

    def read(self) -> str:
        with open(self.filename, 'r') as file:
            return file.read()


class JSONHandler(FileHandler):

    def read(self):
        with open(self.filename, 'r', encoding='utf-8') as jsonfile:
            return str(json.load(jsonfile))


class CSVHandler(FileHandler):

    def read(self):
        with open(self.filename, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            all_text = '\n'.join(str(row) for row in reader)
            return all_text


if __name__ == '__main__':
    list_file_handlers = [
        FileHandler(filename='data/text.txt'),
        JSONHandler(filename='data/recipes.json'),
        CSVHandler(filename='data/user_info.csv'),
    ]
    for handler in list_file_handlers:
        print(handler.read())
        print('-'*50)
