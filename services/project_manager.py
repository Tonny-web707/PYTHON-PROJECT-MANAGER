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

        user = self.get_user(user_id)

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

        user.add_project(project_id)

        user_record = next(
            u for u in self.data["users"]
            if u["user_id"] == user_id
        )
        user_record["projects"] = user.projects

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

        project = self.get_project(project_id)

        task_id = len(self.data["tasks"]) + 1

        task = Task(title, task_id, project_id)

        self.data["tasks"].append({
            "task_id": task.task_id,
            "title": task.title,
            "project_id": task.project_id,
            "status": task.status,
            "assigned_to": task.assigned_to
        })

        project.add_task(task_id)

        project_record = next(
            p for p in self.data["projects"]
            if p["project_id"] == project_id
        )
        project_record["tasks"] = project.tasks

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

        task_data = next(
            (t for t in self.data["tasks"]
             if t["task_id"] == task_id),
            None
        )

        if task_data is None:
            raise ValueError("Task not found.")

        user_exists = any(
            u["user_id"] == user_id
            for u in self.data["users"]
        )

        if not user_exists:
            raise ValueError("User not found.")

        task = Task.from_dict(task_data)
        task.assign_user(user_id)

        task_data["assigned_to"] = task.assigned_to

        self.save()


    
    def complete_task(self, task_id):
        """Mark a task as completed."""

        task_data = next(
            (t for t in self.data["tasks"]
             if t["task_id"] == task_id),
            None
        )

        if task_data is None:
            raise ValueError("Task not found.")

        task = Task.from_dict(task_data)
        task.complete()

        task_data["status"] = task.status

        self.save()

    
    def update_project(self, project_id, title=None,
                       description=None, due_date=None):
        """Update project information."""

        project_data = next(
            (p for p in self.data["projects"]
             if p["project_id"] == project_id),
            None
        )

        if project_data is None:
            raise ValueError("Project not found.")

        project = Project.from_dict(project_data)

        if title is not None:
            project.title = title

        if description is not None:
            project.description = description

        if due_date is not None:
            project.due_date = due_date

        project_data["title"] = project.title
        project_data["description"] = project.description
        project_data["due_date"] = project.due_date

        self.save()

   

    def update_task(self, task_id, title=None):
        """Update an existing task."""

        task_data = next(
            (t for t in self.data["tasks"]
             if t["task_id"] == task_id),
            None
        )

        if task_data is None:
            raise ValueError("Task not found.")

        task = Task.from_dict(task_data)

        if title is not None:
            task.title = title

        task_data["title"] = task.title

        self.save()

    
    def get_user(self, user_id):
        """Retrieve a user as a User object."""
        user_data = next(
            (u for u in self.data["users"]
             if u["user_id"] == user_id),
            None
        )

        if user_data is None:
            raise ValueError("User not found.")

        return User.from_dict(user_data)

    
    def get_project(self, project_id):
        """Retrieve a project as a Project object."""
        project_data = next(
            (p for p in self.data["projects"]
             if p["project_id"] == project_id),
            None
        )

        if project_data is None:
            raise ValueError("Project not found.")

        return Project.from_dict(project_data)
