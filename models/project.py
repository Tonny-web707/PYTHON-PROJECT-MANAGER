class Project:
    """Represent a project."""

    def __init__(self, title, description, due_date, project_id, owner_id):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.project_id = project_id
        self.owner_id = owner_id
        self.tasks = []

    def add_task(self, task_id):
        """Add a task to the project."""
        if task_id not in self.tasks:
            self.tasks.append(task_id)

    def __str__(self):
        return (
            f"Project: {self.title} | "
            f"Due: {self.due_date}"
        )