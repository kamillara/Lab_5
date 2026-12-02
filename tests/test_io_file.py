"""Тесты загрузки TXT и CSV."""

import pytest

from num_series.io_file import (
    load_series_txt,
    load_series_csv,
    load_series_auto,
)


def test_load_txt(tmp_path):
    path = tmp_path / "series.txt"
    path.write_text("1\n2\n3\n", encoding="utf-8")

    assert load_series_txt(path) == [1.0, 2.0, 3.0]


def test_load_txt_with_comments(tmp_path):
    path = tmp_path / "series.txt"
    path.write_text("# comment\n1\n\n2\n", encoding="utf-8")

    assert load_series_txt(path) == [1.0, 2.0]


def test_load_txt_invalid_value(tmp_path):
    path = tmp_path / "series.txt"
    path.write_text("1\nabc\n3\n", encoding="utf-8")

    with pytest.raises(ValueError, match="некорректное число"):
        load_series_txt(path)


def test_load_txt_empty(tmp_path):
    path = tmp_path / "empty.txt"
    path.write_text("# only comment\n", encoding="utf-8")

    with pytest.raises(ValueError):
        load_series_txt(path)


def test_load_csv(tmp_path):
    path = tmp_path / "series.csv"
    path.write_text("1,2,3\n", encoding="utf-8")

    assert load_series_csv(path) == [1.0, 2.0, 3.0]


def test_load_csv_semicolon(tmp_path):
    path = tmp_path / "series.csv"
    path.write_text("1;2;3\n", encoding="utf-8")

    assert load_series_csv(path) == [1.0, 2.0, 3.0]


def test_load_csv_with_header(tmp_path):
    path = tmp_path / "series.csv"
    path.write_text("value\n1\n2\n3\n", encoding="utf-8")

    assert load_series_csv(path) == [1.0, 2.0, 3.0]


def test_load_csv_invalid_value(tmp_path):
    path = tmp_path / "series.csv"
    path.write_text("1,abc,3\n", encoding="utf-8")

    with pytest.raises(ValueError):
        load_series_csv(path)


def test_load_auto_txt(tmp_path):
    path = tmp_path / "series.txt"
    path.write_text("1\n2\n", encoding="utf-8")

    assert load_series_auto(path) == [1.0, 2.0]


def test_load_auto_csv(tmp_path):
    path = tmp_path / "series.csv"
    path.write_text("1,2,3\n", encoding="utf-8")

    assert load_series_auto(path) == [1.0, 2.0, 3.0]


def test_load_auto_json(tmp_path):
    path = tmp_path / "series.json"
    path.write_text('{"data": [1, 2]}', encoding="utf-8")

    assert load_series_auto(path) == [1.0, 2.0]


def test_load_auto_unsupported_format(tmp_path):
    path = tmp_path / "series.xml"
    path.write_text("<data/>", encoding="utf-8")

    with pytest.raises(ValueError, match="Неподдерживаемый"):
        load_series_auto(path)


def test_load_missing_file(tmp_path):
    with pytest.raises(ValueError, match="не найден"):
        load_series_txt(tmp_path / "missing.txt")
