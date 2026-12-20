from models.person import Person


class User(Person):
    """Represent a system user."""

    def __init__(self, name, email, user_id):
        super().__init__(name, email)
        self.user_id = user_id
        self.projects = []

    def add_project(self, project_id):
        """Associate a project with this user."""
        if project_id not in self.projects:
            self.projects.append(project_id)

    def __str__(self):
        return f"User: {self.name} | Email: {self.email}"