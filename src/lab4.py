"""Лабораторна робота №4. Обробка рядків та регулярні вирази. Варіант 7."""
import os
import re
from collections import Counter


# ---------- 1. Базові операції з рядками ----------
def find_substring(text, substring):
    """Пошук підрядка в тексті (-1, якщо не знайдено)."""
    _check_str(text, substring)
    return text.find(substring)


def replace_substring(text, old, new):
    """Заміна підрядка в тексті."""
    _check_str(text, old, new)
    return text.replace(old, new)


def split_text(text, delimiter=' '):
    """Розділення тексту за роздільником."""
    _check_str(text, delimiter)
    if delimiter == '':
        raise ValueError("Роздільник не може бути порожнім")
    return text.split(delimiter)


def format_string_f(name, age):
    """Форматування рядка з використанням f-string."""
    return f"Мене звати {name} і мені {age} років."


def format_string_method(name, age):
    """Форматування рядка з використанням методу .format()."""
    return "Мене звати {} і мені {} років.".format(name, age)


def _check_str(*values):
    for v in values:
        if not isinstance(v, str):
            raise TypeError(f"Очікувався рядок, отримано {type(v).__name__}")


# ---------- 2. Регулярні вирази ----------
def extract_emails(text):
    """Витяг email адрес з тексту."""
    _check_str(text)
    return re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b', text)


def validate_email(email):
    """Валідація email."""
    _check_str(email)
    return bool(re.fullmatch(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', email))


def validate_phone_number(number):
    """Валідація українського номера: +380XXXXXXXXX, 380XXXXXXXXX, 0XXXXXXXXX."""
    _check_str(number)
    return bool(re.fullmatch(r'(\+?38)?0\d{9}', number))


def extract_hashtags(text):
    """Витяг хештегів з тексту."""
    _check_str(text)
    return re.findall(r'#\w+', text)


def extract_mentions(text):
    """Витяг згадувань користувачів з тексту."""
    _check_str(text)
    return re.findall(r'@\w+', text)


# ---------- 3. Аналіз тексту ----------
def count_words(text):
    _check_str(text)
    return len(re.findall(r'\w+', text))


def count_sentences(text):
    _check_str(text)
    return len(re.findall(r'[.!?]+', text))


def word_frequency(text):
    _check_str(text)
    return Counter(re.findall(r'\w+', text.lower()))


def analyze_text(text):
    """Комплексний аналіз тексту."""
    return {
        'word_count': count_words(text),
        'sentence_count': count_sentences(text),
        'word_frequency': word_frequency(text).most_common(5),
        'emails': extract_emails(text),
        'hashtags': extract_hashtags(text),
        'mentions': extract_mentions(text),
    }


def analyze_file(path):
    """Аналіз текстового файлу з обробкою помилок."""
    try:
        with open(path, encoding='utf-8') as f:
            return analyze_text(f.read())
    except FileNotFoundError:
        raise FileNotFoundError(f"Файл '{path}' не знайдено")
    except UnicodeDecodeError:
        raise ValueError(f"Файл '{path}' не є текстом у кодуванні UTF-8")


def format_analysis_results(results):
    """Форматування результатів аналізу."""
    output = "Результати аналізу тексту:\n\n"
    output += f"Кількість слів: {results['word_count']}\n"
    output += f"Кількість речень: {results['sentence_count']}\n\n"
    output += "Топ-5 найчастіших слів:\n"
    for word, count in results['word_frequency']:
        output += f"{word}: {count}\n"
    output += f"\nЗнайдені email адреси: {', '.join(results['emails'])}\n"
    output += f"Знайдені хештеги: {', '.join(results['hashtags'])}\n"
    output += f"Знайдені згадування: {', '.join(results['mentions'])}\n"
    return output


# ---------- Варіант 7, завдання 1: обробка адрес ----------
STREET_RE = re.compile(
    r'^(вул\.|вулиця|просп\.|проспект|пров\.|провулок|бульв\.|бульвар|пл\.|площа|наб\.|набережна)\s*',
    re.IGNORECASE)
CITY_RE = re.compile(r'^(м\.|місто)\s*', re.IGNORECASE)
INDEX_RE = re.compile(r'\d{5}')
HOUSE_RE = re.compile(r'(буд\.\s*)?\d+[А-Яа-яІіЇїЄєA-Za-z]?(/\d+)?')


def parse_address(address):
    """Повертає словник {'street', 'city', 'index'}.

    Підтримує порядок «індекс, місто, вулиця, будинок» і зворотний.
    Відсутні складові мають значення None.
    """
    if not isinstance(address, str):
        raise TypeError("Адреса має бути рядком")
    if not address.strip():
        raise ValueError("Адреса не може бути порожньою")

    parts = [p.strip() for p in address.split(',') if p.strip()]
    result = {'street': None, 'city': None, 'index': None}
    skip = set()
    unknown = []

    for i, part in enumerate(parts):
        if i in skip:
            continue
        if INDEX_RE.fullmatch(part):
            result['index'] = part
        elif STREET_RE.match(part):
            street = part
            if i + 1 < len(parts) and HOUSE_RE.fullmatch(parts[i + 1]):
                street += f", {parts[i + 1]}"
                skip.add(i + 1)
            result['street'] = street
        elif CITY_RE.match(part):
            result['city'] = CITY_RE.sub('', part)
        else:
            unknown.append(part)

    if result['city'] is None and unknown:
        result['city'] = unknown[0]
    return result


# ---------- Варіант 7, завдання 2: моделі нейроінтерфейсів ----------
NI_PATTERN = re.compile(r'\bNI-[A-Z]\d+\b')


def extract_neurointerfaces(text):
    """Повертає список моделей нейроінтерфейсів (унікальні, у порядку появи)."""
    if not isinstance(text, str):
        raise TypeError("Текст має бути рядком")
    return list(dict.fromkeys(NI_PATTERN.findall(text)))


DEFAULT_TEXT_PATH = os.path.join(os.path.dirname(__file__), 'data', 'neoterra_text.txt')


def extract_neurointerfaces_from_file(path=DEFAULT_TEXT_PATH):
    """Читає текстовий файл (NeoTerra 3000) і повертає моделі нейроінтерфейсів."""
    try:
        with open(path, encoding='utf-8') as f:
            return extract_neurointerfaces(f.read())
    except FileNotFoundError:
        raise FileNotFoundError(f"Файл '{path}' не знайдено")


def main():
    print("Ласкаво просимо до аналізатора тексту!")
    while True:
        try:
            choice = input("\nОберіть опцію:\n1. Аналіз тексту\n2. Валідація телефону\n"
                           "3. Розбір адреси\n4. Вихід\nВаш вибір: ")
            if choice == '1':
                print(format_analysis_results(analyze_text(input("Введіть текст для аналізу: "))))
            elif choice == '2':
                phone = input("Введіть номер телефону для валідації: ")
                print("Номер телефону валідний." if validate_phone_number(phone)
                      else "Номер телефону невалідний.")
            elif choice == '3':
                print(parse_address(input("Введіть адресу: ")))
            elif choice == '4':
                print("Дякуємо за використання аналізатора!")
                break
            else:
                print("Невірний вибір. Спробуйте ще раз.")
        except (ValueError, TypeError) as e:
            print(f"Некоректні дані: {e}")
        except EOFError:
            break
        except Exception as e:
            print(f"Виникла помилка: {e}")


if __name__ == '__main__':
    main()
