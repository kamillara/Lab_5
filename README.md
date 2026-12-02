# Lab 5 — Обработка числовых рядов

## Описание проекта

Программа предназначена для генерации, анализа и обработки числовых рядов.

Реализованы:
- Генерация случайных числовых рядов.
- Генерация синусоидальных рядов.
- Генерация линейных трендов.
- Расчёт статистических показателей.
- Простое скользящее среднее (SMA).
- Центрированное скользящее среднее (CMA).
- Экспоненциальное скользящее среднее (EMA).
- Реализация SMA с использованием collections.deque.
- Сравнение производительности алгоритмов.
- Загрузка данных из JSON, TXT и CSV.
- Сохранение данных в JSON.
- Экспорт данных в TXT и CSV.

## Структура проекта

```text
Lab_5/
├── main.py
├── num_series/
│   ├── __init__.py
│   ├── generator.py
│   ├── stats.py
│   ├── moving_average.py
│   ├── deque_average.py
│   ├── io_json.py
│   └── io_file.py
├── tests/
├── conftest.py
├── pytest.ini
└── README.md
```

## Установка

Рекомендуется использовать виртуальное окружение.

```bash
python -m venv .venv
source .venv/bin/activate
```

Установка pytest:

```bash
pip install pytest
```

## Запуск программы

Обычный запуск:

```bash
python main.py
```

Генерация случайного ряда:

```bash
python main.py --kind random --n 10
```

Генерация синусоидального ряда:

```bash
python main.py --kind sine --n 20
```

Генерация линейного тренда:

```bash
python main.py --kind trend --n 15
```

Сравнение производительности:

```bash
python main.py --benchmark
```

## Работа с файлами

Сохранение в JSON:

```bash
python main.py --save series.json
```

Загрузка из файла:

```bash
python main.py --load series.json
```

Экспорт в CSV:

```bash
python main.py --load series.json --export series.csv
```

Экспорт в TXT:

```bash
python main.py --load series.json --export series.txt
```

## Запуск тестов

```bash
python -m pytest -v
```

## Используемые технологии

- Python
- argparse
- collections.deque
- json
- csv
- pytest
- time.perf_counter
