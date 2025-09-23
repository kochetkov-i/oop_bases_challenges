"""
У нас есть класс TextProcessor, который содержит в себе методы для работы с текстом.

Задания:
    1. Создайте класс AdvancedTextProcessor, который будет наследником TextProcessor.
    2. Переопределите метод summarize у класса AdvancedTextProcessor таким образом, чтобы он возвращал еще и количество слов в тексте.
       Например: Total text length: 67, total number of words in the text: 10
    3. Создайте экземпляры каждого из двух классов и у каждого экземпляра вызовите все возможные методы.
"""


class TextProcessor:
    def __init__(self, text: str):
        self.text = text

    def to_upper(self) -> str:
        return self.text.upper()

    def summarize(self) -> str:
        return f'Total text length: {len(self.text)}'


class AdvancedTextProcessor(TextProcessor):

    def summarize(self) -> str:
        summarize = super().summarize()
        words_count = len(self.text.split())
        return f'{summarize}, total number of words in the text: {words_count}'

if __name__ == '__main__':
    text_proc = TextProcessor(
        text='Создайте экземпляры каждого из двух классов и у каждого экземпляра вызовите все возможные методы.'
    )
    print(text_proc.to_upper())
    print(text_proc.summarize())
    print('*'*5)

    advanced_proc = AdvancedTextProcessor(
        text='Создайте экземпляры каждого из двух классов и у каждого экземпляра вызовите все возможные методы.'
    )
    print(advanced_proc.to_upper())
    print(advanced_proc.summarize())

