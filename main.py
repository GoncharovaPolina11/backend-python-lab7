from __future__ import annotations

from string_ops import (
    build_feedback_message,
    print_repeated_lines,
    count_substring_case_insensitive,
    print_substring_between,
    detect_latin_in_cyrillic_words,
    is_palindrome,
    normalize_spaces_and_length,
    sentences_to_lines,
    extract_hashtags,
    mask_phone_numbers,
    build_word_frequency,
)


def run_all_string_tasks() -> None:
    """
    ШАГ 10: Последовательно вызывает все функции из шагов 1–9.
    Должна завершаться корректно и без необработанных исключений.
    """
    try:
        print("Шаг 1:")
        msg = build_feedback_message(
            "Иван Петров",
            "Кофе арабика",
            4,
        )
        print(msg)
        print()

        print("Шаг 2:")
        print_repeated_lines(
            prefix="[LOG] ",
            core="Обработка отзыва",
            suffix=" завершена",
            repeats=3,
        )
        print()

        print("Шаг 3:")
        text = "Кофе отличный! кофе вкусный. КОФЕ беру снова."
        sub_count = count_substring_case_insensitive(
            text,
            "кофе",
        )
        print("Количество вхождений 'кофе':", sub_count)
        print()

        print("Шаг 4:")
        s = "Пример_строки_для_среза"
        i, j = 2, 10
        print_substring_between(s, i, j)
        print()

        print("Шаг 5:")
        line1 = "Купил мOлOкO и хлeб"
        line2 = "Все отлично, спасибо"
        line3 = "Заказал Cыр и Kофе"
        bad_lines, bad_words = detect_latin_in_cyrillic_words(
            line1,
            line2,
            line3,
        )
        print("Строки с латинскими символами:", bad_lines)
        print("Количество слов с латинскими буквами:", bad_words)
        print()

        print("Шаг 6:")
        pal = "А роза упала на лапу Азора 12321"
        print("Палиндром?", is_palindrome(pal))
        print()

        print("Шаг 7:")
        messy = "   Это   строка   с   лишними   пробелами   "
        length_after = normalize_spaces_and_length(messy)
        print("Длина после нормализации пробелов:", length_after)
        print()

        print("Шаг 8:")
        multi = (
            "Первое предложение. Второе предложение! "
            "А это третье?  И четвёртое..."
        )
        print(sentences_to_lines(multi))
        print()

        print("Шаг 9 (1):")
        tags_text = "Отзыв: #кофе #Вкусно #2026"
        print("Хэштеги:", extract_hashtags(tags_text))
        print()

        print("Шаг 9 (2):")
        phone_text = (
            "Позвоните мне на +7 999 123-45-67, "
            "обсудим доставку."
        )
        print(mask_phone_numbers(phone_text))
        print()

        print("Шаг 9 (3):")
        freq_text = "Кофе кофе чай. Чай и кофе!"
        print("Частотный словарь:", build_word_frequency(freq_text))
        print()

    except Exception as e:
        print("Произошла ошибка, но она обработана:", str(e))


if __name__ == "__main__":
    run_all_string_tasks()
