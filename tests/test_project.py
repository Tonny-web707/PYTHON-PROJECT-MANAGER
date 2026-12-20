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
    assert project.owner_id == 1


def test_add_task():
    project = Project(
        "CLI Tool", "Python application",
        "2027-01-30", 1, 1
    )

    project.add_task(5)

    assert 5 in project.tasks