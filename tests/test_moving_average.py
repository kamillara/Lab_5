import pytest

from num_series.moving_average import (
    simple_moving_average,
    centered_moving_average,
    exponential_moving_average,
    benchmark_moving_average,
)


# Простая скользящая средняя (SMA)

def test_simple_moving_average():
    assert simple_moving_average([1, 2, 3, 4, 5], 3) == [2, 3, 4]


def test_simple_moving_average_window_one():
    assert simple_moving_average([1, 2, 3], 1) == [1, 2, 3]


def test_simple_moving_average_invalid_window():
    with pytest.raises(ValueError):
        simple_moving_average([1, 2, 3], 0)


def test_simple_moving_average_window_too_large():
    with pytest.raises(ValueError):
        simple_moving_average([1, 2, 3], 5)


def test_simple_moving_average_empty():
    with pytest.raises(ValueError):
        simple_moving_average([], 2)


def test_simple_moving_average_invalid_fractional_window():
    with pytest.raises(ValueError):
        simple_moving_average([1, 2, 3], 1.5)


# Центрированная скользящая средняя (CMA)

def test_centered_moving_average():
    assert centered_moving_average([1, 2, 3, 4, 5], 3) == [2, 3, 4]


def test_centered_moving_average_window_one():
    assert centered_moving_average([1, 2, 3], 1) == [1, 2, 3]


def test_centered_moving_average_even_window():
    with pytest.raises(ValueError):
        centered_moving_average([1, 2, 3, 4], 2)


def test_centered_moving_average_empty():
    with pytest.raises(ValueError):
        centered_moving_average([], 3)


def test_centered_moving_average_window_too_large():
    with pytest.raises(ValueError):
        centered_moving_average([1, 2, 3], 5)


def test_centered_moving_average_invalid_window():
    with pytest.raises(ValueError):
        centered_moving_average([1, 2, 3], 0)


# Экспоненциальная скользящая средняя (EMA)

def test_exponential_moving_average():
    assert exponential_moving_average([10, 20, 30], 0.5) == [10.0, 15.0, 22.5]


def test_exponential_moving_average_alpha_one():
    assert exponential_moving_average([10, 20, 30], 1) == [10.0, 20.0, 30.0]


def test_exponential_moving_average_invalid_alpha():
    with pytest.raises(ValueError):
        exponential_moving_average([1, 2, 3], 0)


def test_exponential_moving_average_empty():
    with pytest.raises(ValueError):
        exponential_moving_average([], 0.5)


def test_exponential_moving_average_alpha_too_large():
    with pytest.raises(ValueError):
        exponential_moving_average([1, 2, 3], 1.5)


# Сравнение производительности

def test_benchmark_moving_average():
    result = benchmark_moving_average([1, 2, 3, 4, 5], 2, repeats=2)

    assert set(result.keys()) == {"list", "deque"}
    assert result["list"] > 0
    assert result["deque"] > 0


def test_benchmark_invalid_repeats():
    with pytest.raises(ValueError):
        benchmark_moving_average([1, 2, 3], 2, repeats=0)


def test_benchmark_invalid_data():
    with pytest.raises(ValueError):
        benchmark_moving_average([], 2, repeats=1)


def test_benchmark_invalid_window():
    with pytest.raises(ValueError):
        benchmark_moving_average([1, 2, 3], 5, repeats=1)
