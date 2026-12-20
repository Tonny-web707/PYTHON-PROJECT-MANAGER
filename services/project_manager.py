from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data


class ProjectManager:
    """Manage users, projects and tasks."""

    def __init__(self):
        self.data = load_data()

    def save(self):
        """Persist all records."""
        save_data(self.data)

    def add_user(self, name, email):
        """Create a new user."""

        if any(u["email"] == email for u in self.data["users"]):
            raise ValueError("Email already exists.")

        user_id = len(self.data["users"]) + 1

        user = User(name, email, user_id)

        self.data["users"].append({
            "user_id": user.user_id,
            "name": user.name,
            "email": user.email,
            "projects": user.projects
        })

        self.save()
        return user

    def list_users(self):
        """Return all registered users."""
        return self.data["users"]

    def add_project(self, user_id, title, description, due_date):
        """Create a project for a particular user."""

        user = next(
            (u for u in self.data["users"]
             if u["user_id"] == user_id),
            None
        )

        if user is None:
            raise ValueError("User not found.")

        project_id = len(self.data["projects"]) + 1

        project = Project(
            title, description, due_date, project_id, user_id
        )

        self.data["projects"].append({
            "project_id": project.project_id,
            "title": project.title,
            "description": project.description,
            "due_date": project.due_date,
            "owner_id": project.owner_id,
            "tasks": project.tasks
        })

        user["projects"].append(project_id)

        self.save()
        return project

    def list_projects(self):
        """Return all projects."""
        return self.data["projects"]

    def user_projects(self, user_id):
        """Display projects belonging to a particular user."""

        return [
            project for project in self.data["projects"]
            if project["owner_id"] == user_id
        ]

    def add_task(self, project_id, title):
        """Create a task under an existing project."""

        project = next(
            (p for p in self.data["projects"]
             if p["project_id"] == project_id),
            None
        )

        if project is None:
            raise ValueError("Project not found.")

        task_id = len(self.data["tasks"]) + 1

        task = Task(title, task_id, project_id)

        self.data["tasks"].append({
            "task_id": task.task_id,
            "title": task.title,
            "project_id": task.project_id,
            "status": task.status,
            "assigned_to": task.assigned_to
        })

        project["tasks"].append(task_id)

        self.save()
        return task

    def list_tasks(self, project_id):
        """Return all tasks belonging to a project."""

        return [
            task for task in self.data["tasks"]
            if task["project_id"] == project_id
        ]

    def assign_task(self, task_id, user_id):
        """Assign a user as a task contributor."""

        task = next(
            (t for t in self.data["tasks"]
             if t["task_id"] == task_id),
            None
        )

        user = next(
            (u for u in self.data["users"]
             if u["user_id"] == user_id),
            None
        )

        if task is None or user is None:
            raise ValueError("Task or user not found.")

        task["assigned_to"] = list(set(
            task["assigned_to"] + [user_id]
        ))

        self.save()

    def complete_task(self, task_id):
        """Mark a task as completed."""

        task = next(
            (t for t in self.data["tasks"]
             if t["task_id"] == task_id),
            None
        )

        if task is None:
            raise ValueError("Task not found.")

        task["status"] = "Completed"
        self.save()

    def update_project(self, project_id, title=None,
                       description=None, due_date=None):
        """Update project information."""

        project = next(
            (p for p in self.data["projects"]
             if p["project_id"] == project_id),
            None
        )

        if project is None:
            raise ValueError("Project not found.")

        if title is not None:
            project["title"] = title

        if description is not None:
            project["description"] = description

        if due_date is not None:
            project["due_date"] = due_date

        self.save()

    def update_task(self, task_id, title=None):
        """Update an existing task."""

        task = next(
            (t for t in self.data["tasks"]
             if t["task_id"] == task_id),
            None
        )

        if task is None:
            raise ValueError("Task not found.")

        if title is not None:
            task["title"] = title

        self.save()