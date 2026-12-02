"""Алгоритмы скользящего среднего для числовых рядов."""

import time
from typing import List, Sequence

from .deque_average import simple_moving_average_deque


def _validate_data(data: Sequence[float]) -> None:
    """Проверка, что числовой ряд не пустой."""
    if not data:
        raise ValueError("Ряд пуст: невозможно вычислить скользящую среднюю")


def simple_moving_average(
    data: Sequence[float],
    window: int
) -> List[float]:
    """
    Простая скользящая средняя (SMA).

    Используется алгоритм бегущей суммы с временной сложностью O(n).
    """
    _validate_data(data)

    if window <= 0 or int(window) != window:
        raise ValueError("Размер окна должен быть положительным целым числом")

    if window > len(data):
        raise ValueError(
            f"Размер окна ({window}) больше длины ряда ({len(data)})"
        )

    window = int(window)

    current_sum = sum(data[:window])
    result = [current_sum / window]

    for i in range(window, len(data)):
        current_sum += data[i] - data[i - window]
        result.append(current_sum / window)

    return result


def centered_moving_average(
    data: Sequence[float],
    window: int
) -> List[float]:
    """
    Центрированная скользящая средняя (CMA).

    Размер окна должен быть нечётным.
    """
    _validate_data(data)

    if window <= 0 or int(window) != window:
        raise ValueError("Размер окна должен быть положительным целым числом")

    if window % 2 == 0:
        raise ValueError("Для центрированной средней окно должно быть нечётным")

    if window > len(data):
        raise ValueError(
            f"Размер окна ({window}) больше длины ряда ({len(data)})"
        )

    window = int(window)
    half = window // 2

    result = []

    for i in range(half, len(data) - half):
        start = i - half
        end = i + half + 1
        result.append(sum(data[start:end]) / window)

    return result


def exponential_moving_average(
    data: Sequence[float],
    alpha: float
) -> List[float]:
    """
    Экспоненциальная скользящая средняя (EMA).

    EMA[0] = data[0]
    EMA[i] = alpha * data[i] + (1 - alpha) * EMA[i - 1]
    """
    _validate_data(data)

    if not 0 < alpha <= 1:
        raise ValueError("Коэффициент alpha должен находиться в диапазоне (0, 1]")

    result = [float(data[0])]

    for i in range(1, len(data)):
        value = alpha * data[i] + (1 - alpha) * result[-1]
        result.append(value)

    return result


def benchmark_moving_average(
    data: Sequence[float],
    window: int,
    repeats: int = 1000
) -> dict:
    """
    Сравнение скорости SMA для реализаций на list и deque.

    Возвращает среднее время выполнения каждой реализации в секундах.
    """
    if repeats <= 0:
        raise ValueError("Количество повторов должно быть положительным")

    # Проверяем корректность входных данных и размера окна.
    simple_moving_average(data, window)
    simple_moving_average_deque(data, window)

    # Замер времени list-реализации.
    t0 = time.perf_counter()

    for _ in range(repeats):
        simple_moving_average(data, window)

    t_list = (time.perf_counter() - t0) / repeats

    # Замер времени deque-реализации.
    t0 = time.perf_counter()

    for _ in range(repeats):
        simple_moving_average_deque(data, window)

    t_deque = (time.perf_counter() - t0) / repeats

    return {
        "list": t_list,
        "deque": t_deque,
    }
