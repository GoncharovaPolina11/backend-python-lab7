from __future__ import annotations

import re
from typing import Dict, List, Tuple


def make_user_tag(name: str) -> str:
    """
    Вспомогательная функция: создаём "тег" пользователя.
    Используется в шаге 1 как результат вызова другой функции.
    """
    safe = name.strip().replace(" ", "_")
    return f"@{safe}"


def build_feedback_message(user_name: str, product_name: str, rating: int) -> str:
    """
    ШАГ 1: Функция принимает минимум 3 параметра.
    Внутри есть заранее определённая строка-шаблон, куда подставляются значения:
    1.1. Одно значение — строка (product_name)
    1.2. Одно значение — результат арифметической операции (rating * 2)
    1.3. Одно значение — результат вызова другой функции (make_user_tag)
    """
    template = (
        "Пользователь {tag} оставил отзыв о товаре '{product}'. "
        "Оценка: {rating}/5. Бонусные баллы: {points}."
    )
    tag = make_user_tag(user_name)
    points = rating * 2
    product = product_name
    return template.format(
        tag=tag,
        product=product,
        rating=rating,
        points=points,
    )


def print_repeated_lines(prefix: str, core: str, suffix: str, repeats: int) -> None:
    """
    ШАГ 2: Формирует строку из повторений комбинации других строк.
    Выводит результат так, чтобы каждое повторение было на отдельной строке.

    Реальная логика: печать "шаблонных строк" отчёта/лога.
    """
    if repeats <= 0:
        print("")
        return

    block = f"{prefix}{core}{suffix}"
    result = (block + "\n") * repeats
    print(result.rstrip("\n"))


def count_substring_case_insensitive(text: str, sub: str) -> int:
    """
    ШАГ 3: Считает количество вхождений подстроки в строку без учёта регистра.
    """
    if not sub:
        return 0
    return text.lower().count(sub.lower())


def print_substring_between(text: str, i: int, j: int) -> None:
    """
    ШАГ 4: Принимает строку и выводит подстроку между двумя индексами.
    Индексы должны быть > 0 и < len(text) - 1.
    Тело функции написано в одну строку.
    """
    print(text[i:j])


def detect_latin_in_cyrillic_words(*lines: str) -> Tuple[List[str], int]:
    """
    ШАГ 5: Принимает произвольное количество строк.
    Строки содержат кириллицу и могут содержать латинские буквы,
    которые визуально похожи на кириллицу.

    Функция ищет слова, в которых содержатся латинские буквы.
    Возвращает:
    - список строк, где были обнаружены латинские символы
    - количество слов (суммарно по всем строкам), где была хотя бы одна латинская буква
    """
    latin_lookalikes = set("ABCEHKMOPTXYaebkopctxy")
    lines_with_latin: List[str] = []
    words_with_latin_count = 0

    for line in lines:
        words = [w for w in re.split(r"\s+", line.strip()) if w]
        found_in_line = False

        for word in words:
            if any(ch in latin_lookalikes for ch in word):
                words_with_latin_count += 1
                found_in_line = True

        if found_in_line:
            lines_with_latin.append(line)

    return lines_with_latin, words_with_latin_count


def is_palindrome(text: str) -> bool:
    """
    ШАГ 6: Определяет, является ли строка палиндромом.
    Игнорируем пробелы и знаки препинания, сравниваем без учёта регистра.
    """
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def normalize_spaces_and_length(text: str) -> int:
    """
    ШАГ 7: Убирает лишние пробелы:
    - удаляет пробелы в начале и конце
    - между словами оставляет один пробел

    Возвращает длину строки после удаления лишних пробелов.
    """
    normalized = " ".join(text.split())
    return len(normalized)


def sentences_to_lines(text: str) -> str:
    """
    ШАГ 8: Принимает текст из нескольких предложений.
    Заменяет символы окончания предложения на перенос строки.
    Для простоты считаем окончанием предложения: '.', '!', '?'
    """
    result = re.sub(r"[.!?]+", "\n", text)
    result = "\n".join(
        line.strip()
        for line in result.splitlines()
        if line.strip()
    )
    return result


def extract_hashtags(text: str) -> List[str]:
    """
    ШАГ 9 (функция 1): Извлекает хэштеги из текста.
    Реальная логика: поиск тегов в отзыве.
    """
    return re.findall(r"#([A-Za-zА-Яа-я0-9_]+)", text)


def mask_phone_numbers(text: str) -> str:
    """
    ШАГ 9 (функция 2): Маскирует телефонные номера, чтобы не хранить ПДн.
    Пример: +7 999 123-45-67 -> +7 *** ***-**-**
    """
    pattern = r"(\+?\d[\d\s\-\(\)]{8,}\d)"

    def repl(match: re.Match) -> str:
        raw = match.group(1)
        digits = re.sub(r"\D", "", raw)
        if len(digits) < 10:
            return raw
        return raw[:2] + " *** ***-**-**"

    return re.sub(pattern, repl, text)


def build_word_frequency(text: str) -> Dict[str, int]:
    """
    ШАГ 9 (функция 3): Строит частотный словарь слов.
    Реальная логика: мини-аналитика по отзывам.
    """
    words = re.findall(r"[A-Za-zА-Яа-я0-9]+", text.lower())
    freq: Dict[str, int] = {}

    for word in words:
        freq[word] = freq.get(word, 0) + 1

    return freq
