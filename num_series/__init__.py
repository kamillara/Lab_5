"""Пакет алгоритмической обработки числовых рядов.

Публичный API пакета:
- Генерация числовых рядов.
- Расчёт статистических показателей.
- Вычисление скользящих средних.
- Сравнение производительности алгоритмов.
- Загрузка и сохранение числовых рядов.
"""

from .generator import random_series, sine_series, trend_series

from .stats import mean, median, spread, summarize

from .moving_average import (
    simple_moving_average,
    centered_moving_average,
    exponential_moving_average,
    benchmark_moving_average,
)

from .deque_average import (
    simple_moving_average_deque,
)

from .io_json import (
    save_series_json,
    load_series_json,
)

from .io_file import (
    load_series_txt,
    load_series_csv,
    load_series_auto,
)

__all__ = [
    # Генерация рядов
    "random_series",
    "sine_series",
    "trend_series",

    # Статистика
    "mean",
    "median",
    "spread",
    "summarize",

    # Скользящие средние
    "simple_moving_average",
    "centered_moving_average",
    "exponential_moving_average",

    # Реализация через deque
    "simple_moving_average_deque",

    # Benchmark
    "benchmark_moving_average",

    # JSON
    "save_series_json",
    "load_series_json",

    # TXT и CSV
    "load_series_txt",
    "load_series_csv",
    "load_series_auto",
]

__version__ = "1.1.0"
