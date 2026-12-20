
from models.person import Person


class User(Person):
    """Represent a system user."""

    total_users = 0

    def __init__(self, name, email, user_id):
        super().__init__(name, email)
        self.user_id = user_id
        self.projects = []
        User.total_users += 1

    @property
    def user_id(self):
        return self._user_id

    @user_id.setter
    def user_id(self, value):
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise ValueError("User ID must be a positive integer.")
        self._user_id = value

    def add_project(self, project_id):
        """Associate a project with this user."""
        if project_id not in self.projects:
            self.projects.append(project_id)

    @classmethod
    def from_dict(cls, data):
        """Create a User object from a dictionary."""
        user = cls(
            data["name"],
            data["email"],
            data["user_id"]
        )
        user.projects = data.get("projects", [])
        return user

    def __str__(self):
        return f"User: {self.name} | Email: {self.email}"
