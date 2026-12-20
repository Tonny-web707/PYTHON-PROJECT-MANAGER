
import pytest

from models.person import Person
from models.user import User


def test_user_creation():
    user = User("Alex", "alex@gmail.com", 1)

    assert user.name == "Alex"
    assert user.email == "alex@gmail.com"
    assert user.user_id == 1


def test_user_add_project():
    user = User("Alex", "alex@gmail.com", 1)

    user.add_project(10)

    assert 10 in user.projects


def test_user_does_not_add_duplicate_project():
    user = User("Alex", "alex@gmail.com", 1)

    user.add_project(10)
    user.add_project(10)

    assert user.projects == [10]


def test_user_inherits_from_person():
    user = User("Alex", "alex@gmail.com", 1)

    assert isinstance(user, Person)


def test_user_from_dict():
    data = {
        "user_id": 2,
        "name": "Mercy",
        "email": "mercy@gmail.com",
        "projects": [1, 2]
    }

    user = User.from_dict(data)

    assert user.name == "Mercy"
    assert user.email == "mercy@gmail.com"
    assert user.user_id == 2
    assert user.projects == [1, 2]


def test_user_rejects_empty_name():
    with pytest.raises(ValueError):
        User("", "alex@gmail.com", 1)


def test_user_rejects_invalid_email():
    with pytest.raises(ValueError):
        User("Alex", "invalid-email", 1)


def test_user_rejects_invalid_id():
    with pytest.raises(ValueError):
        User("Alex", "alex@gmail.com", 0)
