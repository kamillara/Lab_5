"""Генерация числовых рядов."""

import math
import random
from typing import List, Optional, Sequence


def _validate_n(n: int) -> None:
    """Проверяет, что длина ряда — положительное целое число."""
    try:
        is_positive_int = (n > 0) and (int(n) == n)
    except (TypeError, ValueError) as err:
        raise ValueError(
            f"n должно быть положительным целым числом "
            f"(получено: {n!r}; причина: {err.args[0]})"
        ) from err

    if not is_positive_int:
        raise ValueError(
            f"n должно быть положительным целым числом (получено: {n!r})"
        )


def random_series(
    n: int,
    low: float = -100.0,
    high: float = 100.0,
    seed: Optional[int] = None,
) -> List[float]:
    """Генерирует ряд случайных чисел равномерного распределения."""
    _validate_n(n)

    if low >= high:
        raise ValueError("low должен быть меньше high")

    rng = random.Random(seed)
    return [rng.uniform(low, high) for _ in range(n)]


def sine_series(
    n: int,
    amplitude: float = 1.0,
    frequency: float = 1.0,
    noise: float = 0.0,
    seed: Optional[int] = None,
) -> List[float]:
    """Генерирует синусоидальный ряд с возможным шумом."""
    _validate_n(n)

    rng = random.Random(seed)

    return [
        amplitude * math.sin(2 * math.pi * frequency * i / n)
        + (rng.uniform(-noise, noise) if noise else 0.0)
        for i in range(n)
    ]


def trend_series(
    n: int,
    start: float = 0.0,
    step: float = 1.0,
    noise: float = 0.0,
    seed: Optional[int] = None,
) -> List[float]:
    """Генерирует ряд с линейным трендом и возможным шумом."""
    _validate_n(n)

    rng = random.Random(seed)

    return [
        start + step * i
        + (rng.uniform(-noise, noise) if noise else 0.0)
        for i in range(n)
    ]


def discrete_series(
    n: int = 1000,
    values: Sequence[int] = (1, 2, 3, 4, 5),
    weights: Sequence[int] = (1, 2, 4, 2, 1),
    seed: Optional[int] = None,
) -> List[int]:
    """Генерирует ряд из дискретного распределения.

    По умолчанию используются значения [1, 2, 3, 4, 5]
    с весами [1, 2, 4, 2, 1].
    """
    _validate_n(n)

    if not values:
        raise ValueError("Список values не должен быть пустым")

    if len(values) != len(weights):
        raise ValueError("Количество весов должно совпадать с количеством значений")

    if any(weight < 0 for weight in weights):
        raise ValueError("Веса не могут быть отрицательными")

    if sum(weights) <= 0:
        raise ValueError("Сумма весов должна быть больше нуля")

    rng = random.Random(seed)

    return rng.choices(
        population=list(values),
        weights=list(weights),
        k=int(n),
    )
