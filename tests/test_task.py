from models.task import Task


def test_task_creation():
    task = Task("Build database", 1, 1)

    assert task.title == "Build database"
    assert task.status == "Pending"


def test_complete_task():
    task = Task("Build database", 1, 1)

    task.complete()

    assert task.status == "Completed"


def test_assign_user():
    task = Task("Build database", 1, 1)

    task.assign_user(2)

    assert 2 in task.assigned_to