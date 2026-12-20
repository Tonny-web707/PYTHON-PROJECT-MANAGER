class Task:
    """Represent a task belonging to a project."""

    def __init__(self, title, task_id, project_id):
        self.title = title
        self.task_id = task_id
        self.project_id = project_id
        self.status = "Pending"
        self.assigned_to = []

    def assign_user(self, user_id):
        """Assign a contributor to the task."""
        if user_id not in self.assigned_to:
            self.assigned_to.append(user_id)

    def complete(self):
        """Mark the task as completed."""
        self.status = "Completed"

    def __str__(self):
        return f"{self.title} - {self.status}"