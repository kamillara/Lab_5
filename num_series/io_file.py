"""Загрузка числовых рядов из TXT и CSV."""

import csv
from pathlib import Path

from .io_json import load_series_json


def _check_file(file_path: str | Path) -> Path:
    """Проверяет существование файла."""
    path = Path(file_path)

    if not path.exists():
        raise ValueError(f"Файл не найден: {path}")

    if not path.is_file():
        raise ValueError(f"Указанный путь не является файлом: {path}")

    return path


def load_series_txt(file_path: str | Path) -> list[float]:
    """Загружает числа из TXT.

    Пустые строки и строки-комментарии (#) пропускаются.
    """
    path = _check_file(file_path)
    result = []

    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError) as err:
        raise ValueError(f"Не удалось прочитать TXT-файл: {err}") from err

    for line_number, line in enumerate(lines, start=1):
        value = line.strip()

        if not value or value.startswith("#"):
            continue

        try:
            result.append(float(value))
        except ValueError as err:
            raise ValueError(
                f"{path}:{line_number}: некорректное число {value!r}"
            ) from err

    if not result:
        raise ValueError(f"Файл {path} не содержит чисел")

    return result


def load_series_csv(file_path: str | Path) -> list[float]:
    """Загружает числа из CSV.

    Поддерживает запятую и точку с запятой в качестве
    разделителей, а также необязательную строку заголовка.
    """
    path = _check_file(file_path)
    result = []

    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError) as err:
        raise ValueError(f"Не удалось прочитать CSV-файл: {err}") from err

    for line_number, line in enumerate(lines, start=1):
        line = line.strip()

        if not line or line.startswith("#"):
            continue

        # Поддержка обоих разделителей.
        normalized = line.replace(";", ",")
        parts = next(csv.reader([normalized]))

        for part in parts:
            value = part.strip()

            if not value:
                continue

            try:
                result.append(float(value))
            except ValueError as err:
                # Первая непустая строка может быть заголовком.
                if not result and line_number == 1:
                    break

                raise ValueError(
                    f"{path}:{line_number}: "
                    f"некорректное число {value!r}"
                ) from err

    if not result:
        raise ValueError(f"Файл {path} не содержит чисел")

    return result


def load_series_auto(file_path: str | Path) -> list[float]:
    """Автоматически выбирает загрузчик по расширению файла."""
    path = Path(file_path)
    suffix = path.suffix.lower()

    if suffix == ".json":
        return load_series_json(path)

    if suffix == ".txt":
        return load_series_txt(path)

    if suffix == ".csv":
        return load_series_csv(path)

    raise ValueError(
        f"Неподдерживаемый формат файла: {suffix!r}"
    )


__all__ = [
    "load_series_txt",
    "load_series_csv",
    "load_series_auto",
]
