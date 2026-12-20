
import pytest

from models.task import Task


def test_task_creation():
    task = Task("Build database", 1, 1)

    assert task.title == "Build database"
    assert task.status == "Pending"
    assert task.task_id == 1
    assert task.project_id == 1


def test_complete_task():
    task = Task("Build database", 1, 1)

    task.complete()

    assert task.status == "Completed"


def test_assign_user():
    task = Task("Build database", 1, 1)

    task.assign_user(2)

    assert 2 in task.assigned_to


def test_assign_multiple_users():
    task = Task("Build database", 1, 1)

    task.assign_user(2)
    task.assign_user(3)

    assert task.assigned_to == [2, 3]


def test_task_does_not_assign_duplicate_users():
    task = Task("Build database", 1, 1)

    task.assign_user(2)
    task.assign_user(2)

    assert task.assigned_to == [2]


def test_task_from_dict():
    data = {
        "task_id": 2,
        "title": "Test application",
        "project_id": 1,
        "status": "Completed",
        "assigned_to": [2, 3]
    }

    task = Task.from_dict(data)

    assert task.title == "Test application"
    assert task.status == "Completed"
    assert task.assigned_to == [2, 3]


def test_task_rejects_empty_title():
    with pytest.raises(ValueError):
        Task("", 1, 1)


def test_task_rejects_invalid_id():
    with pytest.raises(ValueError):
        Task("Build database", 0, 1)


def test_task_rejects_invalid_status():
    with pytest.raises(ValueError):
        task = Task("Build database", 1, 1)
        task.status = "Unknown"


def test_task_rejects_invalid_user_id():
    task = Task("Build database", 1, 1)

    with pytest.raises(ValueError):
        task.assign_user(0)
