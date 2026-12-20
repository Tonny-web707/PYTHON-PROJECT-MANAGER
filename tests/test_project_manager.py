
import pytest

from services.project_manager import ProjectManager


def test_add_user_and_project(tmp_path, monkeypatch):
    from utils import storage

    database = tmp_path / "database.json"
    monkeypatch.setattr(storage, "DATABASE_FILE", str(database))

    manager = ProjectManager()

    user = manager.add_user("Alex", "alex@gmail.com")
    project = manager.add_project(
        user.user_id,
        "CLI Application",
        "Build a Python CLI",
        "2027-03-30"
    )

    assert project.owner_id == user.user_id
    assert project.project_id == 1
    assert manager.data["users"][0]["projects"] == [1]


def test_add_task_to_project(tmp_path, monkeypatch):
    from utils import storage

    database = tmp_path / "database.json"
    monkeypatch.setattr(storage, "DATABASE_FILE", str(database))

    manager = ProjectManager()
    user = manager.add_user("Alex", "alex@gmail.com")

    project = manager.add_project(
        user.user_id,
        "CLI Application",
        "Build a Python CLI",
        "2027-03-30"
    )

    task = manager.add_task(project.project_id, "Build database")

    assert task.project_id == project.project_id
    assert manager.data["projects"][0]["tasks"] == [task.task_id]


def test_assign_multiple_users_to_task(tmp_path, monkeypatch):
    from utils import storage

    database = tmp_path / "database.json"
    monkeypatch.setattr(storage, "DATABASE_FILE", str(database))

    manager = ProjectManager()

    user1 = manager.add_user("Alex", "alex@gmail.com")
    user2 = manager.add_user("Mary", "mary@gmail.com")

    project = manager.add_project(
        user1.user_id,
        "CLI Application",
        "Build a Python CLI",
        "2027-03-30"
    )

    task = manager.add_task(project.project_id, "Write tests")

    manager.assign_task(task.task_id, user1.user_id)
    manager.assign_task(task.task_id, user2.user_id)

    assert manager.data["tasks"][0]["assigned_to"] == [1, 2]


def test_complete_task(tmp_path, monkeypatch):
    from utils import storage

    database = tmp_path / "database.json"
    monkeypatch.setattr(storage, "DATABASE_FILE", str(database))

    manager = ProjectManager()
    user = manager.add_user("Alex", "alex@gmail.com")

    project = manager.add_project(
        user.user_id,
        "CLI Application",
        "Build a Python CLI",
        "2027-03-30"
    )

    task = manager.add_task(project.project_id, "Build database")

    manager.complete_task(task.task_id)

    assert manager.data["tasks"][0]["status"] == "Completed"


def test_update_task_rejects_empty_title(tmp_path, monkeypatch):
    from utils import storage

    database = tmp_path / "database.json"
    monkeypatch.setattr(storage, "DATABASE_FILE", str(database))

    manager = ProjectManager()
    user = manager.add_user("Alex", "alex@gmail.com")

    project = manager.add_project(
        user.user_id,
        "CLI Application",
        "Build a Python CLI",
        "2027-03-30"
    )

    task = manager.add_task(project.project_id, "Build database")

    with pytest.raises(ValueError, match="Task title cannot be empty"):
        manager.update_task(task.task_id, title="")

    assert manager.data["tasks"][0]["title"] == "Build database"
