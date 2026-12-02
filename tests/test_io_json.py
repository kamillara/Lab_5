"""Тесты сохранения и загрузки JSON."""

import json
import pytest

from num_series.io_json import save_series_json, load_series_json


def test_save_and_load_json(tmp_path):
    path = tmp_path / "series.json"
    data = [1.0, 2.0, 3.0]

    save_series_json(data, path)
    assert load_series_json(path) == data


def test_save_json_with_metadata(tmp_path):
    path = tmp_path / "series.json"

    save_series_json([1, 2, 3], path, meta={"kind": "test"})
    data, meta = load_series_json(path, with_meta=True)

    assert data == [1.0, 2.0, 3.0]
    assert meta["kind"] == "test"
    assert meta["n"] == 3


def test_load_json_list_format(tmp_path):
    path = tmp_path / "list.json"
    path.write_text("[1, 2, 3]", encoding="utf-8")

    assert load_series_json(path) == [1.0, 2.0, 3.0]


def test_load_json_object_format(tmp_path):
    path = tmp_path / "object.json"
    path.write_text(
        json.dumps({"data": [4, 5], "meta": {"kind": "random"}}),
        encoding="utf-8",
    )

    assert load_series_json(path) == [4.0, 5.0]


def test_load_json_missing_file(tmp_path):
    with pytest.raises(ValueError, match="не найден"):
        load_series_json(tmp_path / "missing.json")


def test_load_json_invalid_json(tmp_path):
    path = tmp_path / "invalid.json"
    path.write_text("{invalid}", encoding="utf-8")

    with pytest.raises(ValueError, match="JSON"):
        load_series_json(path)


def test_load_json_empty_data(tmp_path):
    path = tmp_path / "empty.json"
    path.write_text("[]", encoding="utf-8")

    with pytest.raises(ValueError):
        load_series_json(path)


def test_load_json_without_data_key(tmp_path):
    path = tmp_path / "wrong.json"
    path.write_text('{"meta": {}}', encoding="utf-8")

    with pytest.raises(ValueError):
        load_series_json(path)


def test_save_empty_data(tmp_path):
    with pytest.raises(ValueError):
        save_series_json([], tmp_path / "empty.json")


def test_load_json_invalid_value(tmp_path):
    path = tmp_path / "wrong_value.json"
    path.write_text('{"data": [1, "abc", 3]}', encoding="utf-8")

    with pytest.raises(ValueError):
        load_series_json(path)
