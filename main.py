"""Точка входа: обработка числовых рядов."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List

from num_series import (
    random_series,
    sine_series,
    trend_series,
    discrete_series,
    summarize,
    quartiles,
    simple_moving_average,
    weighted_moving_average,
    centered_moving_average,
    exponential_moving_average,
    benchmark_moving_average,
    save_series_json,
    load_series_auto,
)


def build_series(kind: str, n: int, seed: int) -> List[float]:
    """Генерирует числовой ряд заданного типа."""

    if kind == "random":
        return random_series(n, low=-50, high=50, seed=seed)

    if kind == "sine":
        return sine_series(
            n, amplitude=10, frequency=2, noise=1.5, seed=seed
        )

    if kind == "trend":
        return trend_series(
            n, start=0, step=1.0, noise=0.5, seed=seed
        )

    if kind == "discrete":
        return discrete_series(n, seed=seed)

    raise ValueError(f"Неизвестный тип ряда: {kind!r}")


def print_series(title: str, values: List[float]) -> None:
    """Печатает числовой ряд."""
    print(f"\n{title} (n={len(values)}):")
    print(" " + " ".join(f"{v:>10.3f}" for v in values))


def print_header(kind: str, n: int) -> None:
    """Печатает заголовок отчёта."""
    print("=" * 60)
    print(f"Тип ряда: {kind}, n = {n}")
    print("-" * 60)


def print_stats(stats: dict, quartile_stats: dict) -> None:
    """Печатает статистические показатели."""
    print(f"Количество элементов    : {stats['count']}")
    print(f"Среднее арифметическое  : {stats['mean']:>10.4f}")
    print(f"Медиана                 : {stats['median']:>10.4f}")
    print(f"Размах (max - min)      : {stats['spread']:>10.4f}")
    print(
        f"min / max               : "
        f"{stats['min']:>10.4f} / {stats['max']:.4f}"
    )

    print("\nДополнительная статистика:")
    print(f"Первый квартиль (Q1)    : {quartile_stats['q1']:>10.4f}")
    print(f"Третий квартиль (Q3)    : {quartile_stats['q3']:>10.4f}")
    print(f"Межквартильный размах   : {quartile_stats['iqr']:>10.4f}")


def export_series(data: List[float], file_path: str) -> None:
    """Экспортирует числовой ряд в TXT или CSV."""
    path = Path(file_path)
    suffix = path.suffix.lower()

    if suffix == ".txt":
        content = "\n".join(str(value) for value in data)

    elif suffix == ".csv":
        content = "value\n" + "\n".join(str(value) for value in data)

    else:
        raise ValueError(
            "Экспорт поддерживает только форматы .txt и .csv"
        )

    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content + "\n", encoding="utf-8")
    except OSError as err:
        raise ValueError(
            f"Не удалось экспортировать файл: {err}"
        ) from err


def build_parser() -> argparse.ArgumentParser:
    """Создаёт парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="Алгоритмическая обработка числовых рядов",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )

    parser.add_argument(
        "--kind",
        choices=["random", "sine", "trend", "discrete"],
        default="sine",
        help="тип генерируемого ряда",
    )

    parser.add_argument(
        "--n",
        type=int,
        default=20,
        help="количество элементов ряда",
    )

    parser.add_argument(
        "--window",
        type=int,
        default=3,
        help="размер окна скользящей средней",
    )

    parser.add_argument(
        "--alpha",
        type=float,
        default=0.3,
        help="коэффициент сглаживания EMA",
    )

    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="начальное значение генератора случайных чисел",
    )

    parser.add_argument(
        "--load",
        type=str,
        help="загрузить ряд из JSON, TXT или CSV",
    )

    parser.add_argument(
        "--save",
        type=str,
        help="сохранить исходный ряд в JSON",
    )

    parser.add_argument(
        "--export",
        type=str,
        help="экспортировать исходный ряд в TXT или CSV",
    )

    parser.add_argument(
        "--benchmark",
        action="store_true",
        help="сравнить скорость SMA для list и deque",
    )

    return parser


def main(argv: List[str] | None = None) -> int:
    """Точка входа программы."""
    args = build_parser().parse_args(argv)

    try:
        # Если указан --load, загружаем данные вместо генерации.
        if args.load:
            data = load_series_auto(args.load)
            kind = f"загрузка: {Path(args.load).name}"
        else:
            data = build_series(args.kind, args.n, args.seed)
            kind = args.kind

        # Сохранение и экспорт исходного ряда.
        if args.save:
            save_series_json(
                data,
                args.save,
                meta={"kind": kind, "seed": args.seed},
            )

        if args.export:
            export_series(data, args.export)

        # Расчёт основной и дополнительной статистики.
        stats = summarize(data)
        quartile_stats = quartiles(data)

        # Расчёт скользящих средних.
        sma = simple_moving_average(data, args.window)

        wma = weighted_moving_average(data, args.window)

        ema = exponential_moving_average(data, args.alpha)

        cma = (
            centered_moving_average(data, args.window)
            if args.window % 2 == 1
            else None
        )

        # Бенчмарк.
        timings = None

        if args.benchmark:
            timings = benchmark_moving_average(
                data, args.window, repeats=1000
            )

    except (ValueError, OSError) as err:
        print(f"Ошибка: {err}", file=sys.stderr)
        return 1

    # Вывод результатов.
    print_header(kind, len(data))

    print_stats(stats, quartile_stats)

    print_series("Исходный ряд", data)

    print_series(
        f"SMA (window={args.window})",
        sma,
    )

    print_series(
        f"WMA (window={args.window})",
        wma,
    )

    print_series(
        f"EMA (alpha={args.alpha})",
        ema,
    )

    if cma is not None:
        print_series(
            f"Центрированное MA (window={args.window})",
            cma,
        )

    if args.save:
        print(f"\nРяд сохранён в JSON: {args.save}")

    if args.export:
        print(f"Ряд экспортирован: {args.export}")

    if timings is not None:
        print("\nСравнение времени выполнения SMA:")
        print(f"list : {timings['list']:.8f} с")
        print(f"deque: {timings['deque']:.8f} с")
        print(
            f"Отношение list/deque: "
            f"{timings['list'] / timings['deque']:.2f}"
        )

    print("=" * 60)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
