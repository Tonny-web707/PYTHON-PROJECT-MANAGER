
import json
import pytest

from utils import storage


def test_load_data():
    data = storage.load_data()

    assert "users" in data
    assert "projects" in data
    assert "tasks" in data


def test_load_data_when_file_is_missing(tmp_path, monkeypatch):
    missing_file = tmp_path / "missing.json"
    monkeypatch.setattr(storage, "DATABASE_FILE", str(missing_file))

    data = storage.load_data()

    assert data == {
        "users": [],
        "projects": [],
        "tasks": []
    }


def test_load_data_with_invalid_json(tmp_path, monkeypatch):
    database = tmp_path / "database.json"
    database.write_text("{invalid json")

    monkeypatch.setattr(storage, "DATABASE_FILE", str(database))

    with pytest.raises(ValueError, match="invalid JSON"):
        storage.load_data()


def test_load_data_with_invalid_section(tmp_path, monkeypatch):
    database = tmp_path / "database.json"
    database.write_text(json.dumps({
        "users": [],
        "projects": "invalid",
        "tasks": []
    }))

    monkeypatch.setattr(storage, "DATABASE_FILE", str(database))

    with pytest.raises(ValueError, match="Invalid database section"):
        storage.load_data()


def test_load_data_with_non_dictionary(tmp_path, monkeypatch):
    database = tmp_path / "database.json"
    database.write_text(json.dumps(["users", "projects", "tasks"]))

    monkeypatch.setattr(storage, "DATABASE_FILE", str(database))

    with pytest.raises(ValueError, match="Database must contain"):
        storage.load_data()


def test_save_data(tmp_path, monkeypatch):
    database = tmp_path / "data" / "database.json"
    monkeypatch.setattr(storage, "DATABASE_FILE", str(database))

    data = {
        "users": [{"user_id": 1, "name": "Alex"}],
        "projects": [],
        "tasks": []
    }

    storage.save_data(data)

    with open(database, "r") as file:
        saved_data = json.load(file)

    assert saved_data == data
