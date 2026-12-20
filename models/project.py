
class Project:
    """Represent a project."""

    total_projects = 0

    def __init__(self, title, description, due_date, project_id, owner_id):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.project_id = project_id
        self.owner_id = owner_id
        self.tasks = []

        Project.total_projects += 1

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Project title cannot be empty.")
        self._title = value.strip()

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Project description cannot be empty.")
        self._description = value.strip()

    @property
    def due_date(self):
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Due date cannot be empty.")
        self._due_date = value.strip()

    @property
    def project_id(self):
        return self._project_id

    @project_id.setter
    def project_id(self, value):
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise ValueError("Project ID must be a positive integer.")
        self._project_id = value

    @property
    def owner_id(self):
        return self._owner_id

    @owner_id.setter
    def owner_id(self, value):
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise ValueError("Owner ID must be a positive integer.")
        self._owner_id = value

    def add_task(self, task_id):
        """Add a task to the project."""
        if task_id not in self.tasks:
            self.tasks.append(task_id)

    @classmethod
    def from_dict(cls, data):
        """Create a Project object from a dictionary."""
        project = cls(
            data["title"],
            data["description"],
            data["due_date"],
            data["project_id"],
            data["owner_id"]
        )
        project.tasks = data.get("tasks", [])
        return project

    def __str__(self):
        return (
            f"Project: {self.title} | "
            f"Due: {self.due_date}"
        )
