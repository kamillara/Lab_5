"""Сохранение и загрузка числовых рядов в формате JSON."""

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Sequence


def _validate_data(data: Sequence[float]) -> list[float]:
    """Проверяет числовой ряд и возвращает список float."""
    if not data:
        raise ValueError("Ряд пуст: сохранение или загрузка невозможны")

    result = []

    for value in data:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(
                f"Элемент {value!r} не является числом"
            )
        result.append(float(value))

    return result


def save_series_json(
    data: Sequence[float],
    file_path: str | Path,
    meta: dict | None = None,
) -> None:
    """Сохраняет числовой ряд и метаданные в JSON."""
    values = _validate_data(data)

    metadata = dict(meta) if meta is not None else {}
    metadata["n"] = len(values)
    metadata["created"] = datetime.now(timezone.utc).isoformat()

    document = {
        "data": values,
        "meta": metadata,
    }

    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    try:
        path.write_text(
            json.dumps(document, ensure_ascii=False, indent=4),
            encoding="utf-8",
        )
    except OSError as err:
        raise ValueError(f"Не удалось сохранить файл: {err}") from err


def load_series_json(
    file_path: str | Path,
    with_meta: bool = False,
):
    """Загружает ряд из JSON.

    Поддерживает список чисел и объект с полем data.
    При with_meta=True возвращает пару (ряд, метаданные).
    """
    path = Path(file_path)

    if not path.exists():
        raise ValueError(f"Файл не найден: {path}")

    try:
        content = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as err:
        raise ValueError(
            f"Файл не является корректным JSON: {path}"
        ) from err
    except OSError as err:
        raise ValueError(f"Не удалось прочитать файл: {err}") from err

    if isinstance(content, list):
        data = content
        metadata = {}
    elif isinstance(content, dict):
        if "data" not in content:
            raise ValueError("В JSON нет поля 'data'")
        data = content["data"]
        metadata = content.get("meta", {})
    else:
        raise ValueError("Неверная структура JSON")

    if not isinstance(data, list):
        raise ValueError("Поле data должно содержать список")

    values = _validate_data(data)

    if with_meta:
        return values, metadata

    return values


__all__ = ["save_series_json", "load_series_json"]
