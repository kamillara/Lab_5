"""Пакет алгоритмической обработки числовых рядов."""

# Генерация числовых рядов
from .generator import (
    random_series,
    sine_series,
    trend_series,
    discrete_series,
)

# Статистические функции
from .stats import (
    mean,
    median,
    spread,
    quartiles,
    summarize,
)

# Скользящие средние
from .moving_average import (
    simple_moving_average,
    weighted_moving_average,
    centered_moving_average,
    exponential_moving_average,
    benchmark_moving_average,
)

# Реализация SMA через deque
from .deque_average import (
    simple_moving_average_deque,
)

# Работа с JSON
from .io_json import (
    save_series_json,
    load_series_json,
)

# Работа с TXT и CSV
from .io_file import (
    load_series_txt,
    load_series_csv,
    load_series_auto,
)


__all__ = [
    # Генерация
    "random_series",
    "sine_series",
    "trend_series",
    "discrete_series",

    # Статистика
    "mean",
    "median",
    "spread",
    "quartiles",
    "summarize",

    # Скользящие средние
    "simple_moving_average",
    "weighted_moving_average",
    "centered_moving_average",
    "exponential_moving_average",

    # Deque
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
__version__ = "1.2.0"
