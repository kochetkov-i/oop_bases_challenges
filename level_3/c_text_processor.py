"""
У нас есть класс TextProcessor, который содержит в себе методы для работы с текстом.

Задания:
    1. Создайте класс AdvancedTextProcessor, который будет наследником TextProcessor.
    2. Переопределите метод summarize у класса AdvancedTextProcessor таким образом, чтобы он возвращал еще и количество слов в тексте.
       Например: Total text length: 67, total number of words in the text: 10
    3. Создайте экземпляры каждого из двух классов и у каждого экземпляра вызовите все возможные методы.
"""
import dataclasses


@dataclasses.dataclass(frozen=True, kw_only=True)
class TextProcessor:
    text: str

    @property
    def to_upper(self) -> str:
        return self.text.upper()

    @property
    def summarize(self) -> str:
        return f'Total text length: {len(self.text)}'


@dataclasses.dataclass(frozen=True, kw_only=True)
class AdvancedTextProcessor(TextProcessor):
    @property
    def summarize(self) -> str:
        return f'{super().summarize}, total number of words in the text: {len(self.text.split())}'

if __name__ == '__main__':
    text_proc = TextProcessor(
        text='Создайте экземпляры каждого из двух классов и у каждого экземпляра вызовите все возможные методы.'
    )
    print(text_proc.to_upper)
    print(text_proc.summarize)
    print('*'*5)

    advanced_proc = AdvancedTextProcessor(
        text='Создайте экземпляры каждого из двух классов и у каждого экземпляра вызовите все возможные методы.'
    )
    print(advanced_proc.to_upper)
    print(advanced_proc.summarize)

