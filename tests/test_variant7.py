"""Тесты индивидуального варианта 7."""

import pytest

from num_series import (
    discrete_series,
    median,
    quartiles,
    weighted_moving_average,
)


# Проверка генерации дискретного ряда

def test_discrete_series_default_length():
    data = discrete_series(seed=42)
    assert len(data) == 1000


def test_discrete_series_values():
    data = discrete_series(1000, seed=42)
    assert all(value in [1, 2, 3, 4, 5] for value in data)


def test_discrete_series_reproducible():
    assert discrete_series(100, seed=42) == discrete_series(100, seed=42)


def test_discrete_series_invalid_weights():
    with pytest.raises(ValueError):
        discrete_series(10, values=[1, 2], weights=[1])

    with pytest.raises(ValueError):
        discrete_series(10, values=[1, 2], weights=[0, 0])

    with pytest.raises(ValueError):
        discrete_series(10, values=[1, 2], weights=[-1, 2])


# Проверка медианы

def test_median_even():
    assert median([1, 2, 3, 4, 5, 6]) == 3.5


def test_median_odd():
    assert median([1, 2, 3, 4, 5]) == 3.0


def test_median_single_element():
    assert median([7]) == 7.0


# Проверка квартилей и IQR

def test_quartiles_even():
    assert quartiles([1, 2, 3, 4, 5, 6]) == {
        "q1": 2.0,
        "q3": 5.0,
        "iqr": 3.0,
    }


def test_quartiles_odd():
    assert quartiles([1, 2, 3, 4, 5]) == {
        "q1": 1.5,
        "q3": 4.5,
        "iqr": 3.0,
    }


def test_quartiles_single_element():
    assert quartiles([7]) == {
        "q1": 7.0,
        "q3": 7.0,
        "iqr": 0.0,
    }


def test_quartiles_empty():
    with pytest.raises(ValueError):
        quartiles([])


# Проверка WMA

def test_weighted_moving_average():
    result = weighted_moving_average([1, 2, 3, 4, 5], 3)

    assert result == pytest.approx([
        14 / 6,
        20 / 6,
        26 / 6,
    ])


def test_weighted_moving_average_window_one():
    assert weighted_moving_average([5, 10, 15], 1) == [
        5.0, 10.0, 15.0
    ]


def test_weighted_moving_average_invalid_window():
    with pytest.raises(ValueError):
        weighted_moving_average([1, 2, 3], 0)

    with pytest.raises(ValueError):
        weighted_moving_average([1, 2, 3], 4)

    with pytest.raises(ValueError):
        weighted_moving_average([1, 2, 3], True)


def test_weighted_moving_average_empty():
    with pytest.raises(ValueError):
        weighted_moving_average([], 3)
