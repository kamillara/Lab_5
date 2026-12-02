"""Статистические функции для числовых рядов."""

from typing import Dict, Sequence


def _ensure_not_empty(data: Sequence[float]) -> None:
    """Проверяет, что ряд не пустой."""
    if not data:
        raise ValueError("Ряд пуст: расчёт статистики невозможен")


def mean(data: Sequence[float]) -> float:
    """Вычисляет среднее арифметическое."""
    _ensure_not_empty(data)
    return sum(data) / len(data)


def median(data: Sequence[float]) -> float:
    """Вычисляет медиану."""
    _ensure_not_empty(data)

    sorted_data = sorted(data)
    n = len(sorted_data)
    middle = n // 2

    if n % 2 == 1:
        return float(sorted_data[middle])

    return (sorted_data[middle - 1] + sorted_data[middle]) / 2.0


def spread(data: Sequence[float]) -> float:
    """Вычисляет размах: максимум минус минимум."""
    _ensure_not_empty(data)
    return float(max(data) - min(data))


def quartiles(data: Sequence[float]) -> Dict[str, float]:
    """Вычисляет первый и третий квартили и IQR.

    Используется метод медианы половин:
    при нечётном количестве элементов центральный элемент
    не включается ни в нижнюю, ни в верхнюю половину.
    """
    _ensure_not_empty(data)

    sorted_data = sorted(data)
    n = len(sorted_data)
    middle = n // 2

    if n == 1:
        q1 = float(sorted_data[0])
        q3 = float(sorted_data[0])
    else:
        if n % 2 == 0:
            lower_half = sorted_data[:middle]
            upper_half = sorted_data[middle:]
        else:
            lower_half = sorted_data[:middle]
            upper_half = sorted_data[middle + 1:]

        q1 = median(lower_half)
        q3 = median(upper_half)

    return {
        "q1": q1,
        "q3": q3,
        "iqr": q3 - q1,
    }


def summarize(data: Sequence[float]) -> Dict[str, float]:
    """Возвращает основные статистические показатели."""
    _ensure_not_empty(data)

    return {
        "count": len(data),
        "mean": mean(data),
        "median": median(data),
        "spread": spread(data),
        "min": float(min(data)),
        "max": float(max(data)),
    }


__all__ = [
    "mean",
    "median",
    "spread",
    "quartiles",
    "summarize",
]
