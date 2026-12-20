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