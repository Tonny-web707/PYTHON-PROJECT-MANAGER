from utils.storage import load_data


def test_load_data():
    data = load_data()

    assert "users" in data
    assert "projects" in data
    assert "tasks" in data
    