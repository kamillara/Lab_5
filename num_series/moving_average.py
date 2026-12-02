"""Алгоритмы скользящего среднего для числовых рядов."""

import time
from typing import Dict, List, Sequence

from .deque_average import simple_moving_average_deque


def _validate_data(data: Sequence[float]) -> None:
    """Проверяет, что числовой ряд не пустой."""
    if not data:
        raise ValueError(
            "Ряд пуст: невозможно вычислить скользящую среднюю"
        )


def _validate_window(window: int, n: int) -> None:
    """Проверяет корректность размера окна."""
    if (
        not isinstance(window, int)
        or isinstance(window, bool)
        or window <= 0
    ):
        raise ValueError(
            "window должен быть положительным целым числом"
        )

    if window > n:
        raise ValueError(
            f"window ({window}) больше длины ряда ({n})"
        )


def simple_moving_average(
    data: Sequence[float],
    window: int,
) -> List[float]:
    """Вычисляет простую скользящую среднюю (SMA).

    Используется метод скользящей суммы.
    Сложность: O(n) по времени.
    """
    _validate_data(data)
    _validate_window(window, len(data))

    current_sum = sum(data[:window])
    result = [current_sum / window]

    for i in range(window, len(data)):
        current_sum += data[i] - data[i - window]
        result.append(current_sum / window)

    return result


def weighted_moving_average(
    data: Sequence[float],
    window: int,
) -> List[float]:
    """Вычисляет взвешенную скользящую среднюю (WMA).

    Более поздние элементы окна имеют больший вес.
    Для окна 3 используются веса 1, 2, 3.

    Сложность: O(n * window).
    """
    _validate_data(data)
    _validate_window(window, len(data))

    weights = list(range(1, window + 1))
    weight_sum = sum(weights)

    result = []

    for i in range(len(data) - window + 1):
        current_window = data[i:i + window]

        weighted_sum = sum(
            value * weight
            for value, weight in zip(current_window, weights)
        )

        result.append(weighted_sum / weight_sum)

    return result


def centered_moving_average(
    data: Sequence[float],
    window: int,
) -> List[float]:
    """Вычисляет центрированную скользящую среднюю (CMA).

    Размер окна должен быть нечётным.
    Результат короче исходного ряда на window - 1 элементов.
    """
    _validate_data(data)
    _validate_window(window, len(data))

    if window % 2 == 0:
        raise ValueError(
            f"Центрированное MA требует нечётного window, "
            f"получено: {window}"
        )

    half = window // 2
    result = []

    for i in range(half, len(data) - half):
        start = i - half
        end = i + half + 1

        result.append(sum(data[start:end]) / window)

    return result


def exponential_moving_average(
    data: Sequence[float],
    alpha: float,
) -> List[float]:
    """Вычисляет экспоненциальную скользящую среднюю (EMA).

    EMA[0] = data[0]
    EMA[i] = alpha * data[i] + (1 - alpha) * EMA[i-1]
    """
    _validate_data(data)

    if not 0 < alpha <= 1:
        raise ValueError(
            f"alpha должен быть в (0, 1], получено: {alpha}"
        )

    result = [float(data[0])]

    for i in range(1, len(data)):
        value = (
            alpha * data[i]
            + (1 - alpha) * result[-1]
        )

        result.append(value)

    return result


def benchmark_moving_average(
    data: Sequence[float],
    window: int,
    repeats: int = 1000,
) -> Dict[str, float]:
    """Сравнивает скорость SMA для list и deque.

    Возвращает среднее время выполнения в секундах.
    """
    _validate_data(data)
    _validate_window(window, len(data))

    if (
        not isinstance(repeats, int)
        or isinstance(repeats, bool)
        or repeats <= 0
    ):
        raise ValueError(
            "repeats должен быть положительным целым числом"
        )

    # Проверяем обе реализации до начала замера.
    simple_moving_average(data, window)
    simple_moving_average_deque(data, window)

    # Замер реализации через список.
    start = time.perf_counter()

    for _ in range(repeats):
        simple_moving_average(data, window)

    t_list = (time.perf_counter() - start) / repeats

    # Замер реализации через deque.
    start = time.perf_counter()

    for _ in range(repeats):
        simple_moving_average_deque(data, window)

    t_deque = (time.perf_counter() - start) / repeats

    return {
        "list": t_list,
        "deque": t_deque,
    }


__all__ = [
    "simple_moving_average",
    "weighted_moving_average",
    "centered_moving_average",
    "exponential_moving_average",
    "benchmark_moving_average",
]
