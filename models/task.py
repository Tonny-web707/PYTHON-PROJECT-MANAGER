
class Task:
    """Represent a task belonging to a project."""

    total_tasks = 0

    def __init__(self, title, task_id, project_id):
        self.title = title
        self.task_id = task_id
        self.project_id = project_id
        self.status = "Pending"
        self.assigned_to = []

        Task.total_tasks += 1

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Task title cannot be empty.")
        self._title = value.strip()

    @property
    def task_id(self):
        return self._task_id

    @task_id.setter
    def task_id(self, value):
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise ValueError("Task ID must be a positive integer.")
        self._task_id = value

    @property
    def project_id(self):
        return self._project_id

    @project_id.setter
    def project_id(self, value):
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise ValueError("Project ID must be a positive integer.")
        self._project_id = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        allowed_statuses = ["Pending", "Completed"]
        if value not in allowed_statuses:
            raise ValueError("Status must be Pending or Completed.")
        self._status = value

    def assign_user(self, user_id):
        """Assign a user as a task contributor."""
        if not isinstance(user_id, int) or isinstance(user_id, bool) or user_id <= 0:
            raise ValueError("User ID must be a positive integer.")
        if user_id not in self.assigned_to:
            self.assigned_to.append(user_id)

    def complete(self):
        """Mark the task as completed."""
        self.status = "Completed"

    @classmethod
    def from_dict(cls, data):
        """Create a Task object from a dictionary."""
        task = cls(
            data["title"],
            data["task_id"],
            data["project_id"]
        )
        task.status = data.get("status", "Pending")
        task.assigned_to = data.get("assigned_to", [])
        return task

    def __str__(self):
        return f"{self.title} - {self.status}"
