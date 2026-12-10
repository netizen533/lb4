# Лабораторна робота № 4. Обробка рядків та регулярні вирази

**Варіант 7**

## Мета
Поглибити розуміння роботи з рядками в Python, освоїти методи форматування рядків та навчитися ефективно використовувати регулярні вирази для обробки текстової інформації.

## Завдання варіанту 7
1. Обробка адрес: розділення на складові (вулиця, місто, індекс).
2. Моделі нейроінтерфейсів (наприклад, `NI-X7`).

**Контрольне запитання:** Як виконати заміну підрядка за допомогою регулярних виразів?

## Структура проєкту
```
.
├── src/
│   ├── __init__.py
│   ├── lab4.py                 # уся реалізація
│   └── data/
│       └── neoterra_text.txt   # спільний текст «NeoTerra 3000»
├── tests/
│   ├── __init__.py
│   └── test_lab4.py            # unit-тести
├── README.md
└── REPORT.md                   # звіт
```

## Можливості `src/lab4.py`
- **Базові операції з рядками:** `find_substring`, `replace_substring`, `split_text`.
- **Форматування:** `format_string_f` (f-strings), `format_string_method` (`.format()`).
- **Регулярні вирази:** `extract_emails`, `extract_hashtags`, `extract_mentions`, `validate_email`, `validate_phone_number`.
- **Аналіз тексту:** `count_words`, `count_sentences`, `word_frequency`, `analyze_text`, `analyze_file`, `format_analysis_results`.
- **Варіант 7, завдання 1:** `parse_address` — розділення адреси на `street`, `city`, `index`. Підтримує порядки «індекс, місто, вулиця» та «вулиця, місто, індекс».
- **Варіант 7, завдання 2:** `extract_neurointerfaces`, `extract_neurointerfaces_from_file` — пошук моделей нейроінтерфейсів за патерном `\bNI-[A-Z]\d+\b`.
- **Обробка помилок:** `TypeError`, `ValueError`, `FileNotFoundError`; інтерактивне меню захищене від некоректного введення.

## Запуск
Усі команди виконуються з кореня репозиторію.

Програма (інтерактивне меню):
```bash
python src/lab4.py
```

Тести:
```bash
python -m unittest discover -v
```

## Приклад використання
```python
from src.lab4 import parse_address, extract_neurointerfaces_from_file

parse_address("01001, м. Київ, вул. Хрещатик, 22")
# {'street': 'вул. Хрещатик, 22', 'city': 'Київ', 'index': '01001'}

extract_neurointerfaces_from_file()
# ['NI-X7']
```

## Вимоги
Python 3.8+, сторонні бібліотеки не потрібні.
