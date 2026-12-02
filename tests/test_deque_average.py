import pytest

from num_series.deque_average import (
    simple_moving_average_deque,
    centered_moving_average_deque,
    exponential_moving_average_deque,
)


# Простая скользящая средняя (SMA)

def test_simple_moving_average_deque():
    assert simple_moving_average_deque([1, 2, 3, 4, 5], 3) == [2, 3, 4]


def test_deque_window_one():
    assert simple_moving_average_deque([1, 2, 3], 1) == [1, 2, 3]


def test_deque_invalid_window():
    with pytest.raises(ValueError):
        simple_moving_average_deque([1, 2, 3], 0)


def test_deque_empty_data():
    with pytest.raises(ValueError):
        simple_moving_average_deque([], 2)


def test_deque_negative_window():
    with pytest.raises(ValueError):
        simple_moving_average_deque([1, 2, 3], -1)


@pytest.mark.parametrize("window", [1.5, True, "2"])
def test_deque_invalid_window_type(window):
    with pytest.raises(ValueError):
        simple_moving_average_deque([1, 2, 3], window)


def test_deque_window_too_large():
    with pytest.raises(ValueError):
        simple_moving_average_deque([1, 2, 3], 5)


# Центрированная скользящая средняя (CMA)

def test_centered_moving_average_deque():
    assert centered_moving_average_deque([1, 2, 3, 4, 5], 3) == [2, 3, 4]


def test_centered_moving_average_window_one():
    assert centered_moving_average_deque([1, 2, 3], 1) == [1, 2, 3]


def test_centered_moving_average_even_window():
    with pytest.raises(ValueError):
        centered_moving_average_deque([1, 2, 3, 4], 2)


def test_centered_moving_average_empty():
    with pytest.raises(ValueError):
        centered_moving_average_deque([], 3)


def test_centered_moving_average_window_too_large():
    with pytest.raises(ValueError):
        centered_moving_average_deque([1, 2, 3], 5)


# Экспоненциальная скользящая средняя (EMA)

def test_exponential_moving_average_deque():
    assert exponential_moving_average_deque([10, 20, 30], 0.5) == [10.0, 15.0, 22.5]


def test_exponential_moving_average_alpha_one():
    assert exponential_moving_average_deque([10, 20, 30], 1) == [10.0, 20.0, 30.0]


def test_exponential_moving_average_empty():
    with pytest.raises(ValueError):
        exponential_moving_average_deque([], 0.5)


@pytest.mark.parametrize("alpha", [0, -0.5, 1.5])
def test_exponential_moving_average_invalid_alpha(alpha):
    with pytest.raises(ValueError):
        exponential_moving_average_deque([1, 2, 3], alpha)
