
import pytest

from models.project import Project


def test_project_creation():
    project = Project(
        "CLI Tool",
        "Python application",
        "2027-01-30",
        1,
        1
    )

    assert project.title == "CLI Tool"
    assert project.description == "Python application"
    assert project.due_date == "2027-01-30"
    assert project.project_id == 1
    assert project.owner_id == 1


def test_add_task():
    project = Project(
        "CLI Tool",
        "Python application",
        "2027-01-30",
        1,
        1
    )

    project.add_task(5)

    assert 5 in project.tasks


def test_project_does_not_add_duplicate_task():
    project = Project(
        "CLI Tool",
        "Python application",
        "2027-01-30",
        1,
        1
    )

    project.add_task(5)
    project.add_task(5)

    assert project.tasks == [5]


def test_project_from_dict():
    data = {
        "project_id": 2,
        "title": "School Website",
        "description": "Develop school website",
        "due_date": "2027-02-15",
        "owner_id": 2,
        "tasks": [1, 2]
    }

    project = Project.from_dict(data)

    assert project.title == "School Website"
    assert project.owner_id == 2
    assert project.tasks == [1, 2]


def test_project_rejects_empty_title():
    with pytest.raises(ValueError):
        Project("", "Description", "2027-02-15", 1, 1)


def test_project_rejects_empty_description():
    with pytest.raises(ValueError):
        Project("Website", "", "2027-02-15", 1, 1)


def test_project_rejects_invalid_id():
    with pytest.raises(ValueError):
        Project("Website", "Description", "2027-02-15", 0, 1)
