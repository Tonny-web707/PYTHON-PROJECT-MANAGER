import argparse

from rich.console import Console
from rich.table import Table

from services.project_manager import ProjectManager


console = Console()
manager = ProjectManager()


def main():
    parser = argparse.ArgumentParser(
        description="Python Project Management CLI"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # ADD USER
    user_parser = subparsers.add_parser("add-user")
    user_parser.add_argument("--name", required=True)
    user_parser.add_argument("--email", required=True)

    # LIST USERS
    subparsers.add_parser("list-users")

    # ADD PROJECT
    project_parser = subparsers.add_parser("add-project")
    project_parser.add_argument("--user-id", type=int, required=True)
    project_parser.add_argument("--title", required=True)
    project_parser.add_argument("--description", default="")
    project_parser.add_argument("--due-date", required=True)

    # LIST PROJECTS
    subparsers.add_parser("list-projects")

    # USER PROJECTS
    user_projects_parser = subparsers.add_parser("user-projects")
    user_projects_parser.add_argument("--user-id", type=int, required=True)

    # ADD TASK
    task_parser = subparsers.add_parser("add-task")
    task_parser.add_argument("--project-id", type=int, required=True)
    task_parser.add_argument("--title", required=True)

    # LIST TASKS
    list_tasks_parser = subparsers.add_parser("list-tasks")
    list_tasks_parser.add_argument("--project-id", type=int, required=True)

    # ASSIGN TASK
    assign_parser = subparsers.add_parser("assign-task")
    assign_parser.add_argument("--task-id", type=int, required=True)
    assign_parser.add_argument("--user-id", type=int, required=True)

    # COMPLETE TASK
    complete_parser = subparsers.add_parser("complete-task")
    complete_parser.add_argument("--task-id", type=int, required=True)

    # UPDATE PROJECT
    update_project_parser = subparsers.add_parser("update-project")
    update_project_parser.add_argument("--project-id", type=int, required=True)
    update_project_parser.add_argument("--title")
    update_project_parser.add_argument("--description")
    update_project_parser.add_argument("--due-date")

    # UPDATE TASK
    update_task_parser = subparsers.add_parser("update-task")
    update_task_parser.add_argument("--task-id", type=int, required=True)
    update_task_parser.add_argument("--title")

    args = parser.parse_args()

    try:

        if args.command == "add-user":
            user = manager.add_user(args.name, args.email)
            console.print(f"[green]User created: {user}[/green]")

        elif args.command == "list-users":
            table = Table(title="Registered Users")
            table.add_column("ID")
            table.add_column("Name")
            table.add_column("Email")

            for user in manager.list_users():
                table.add_row(
                    str(user["user_id"]),
                    user["name"],
                    user["email"]
                )

            console.print(table)

        elif args.command == "add-project":
            project = manager.add_project(
                args.user_id,
                args.title,
                args.description,
                args.due_date
            )
            console.print(f"[green]Project created: {project}[/green]")

        elif args.command == "list-projects":
            table = Table(title="All Projects")
            table.add_column("ID")
            table.add_column("Title")
            table.add_column("Owner ID")
            table.add_column("Due Date")

            for project in manager.list_projects():
                table.add_row(
                    str(project["project_id"]),
                    project["title"],
                    str(project["owner_id"]),
                    project["due_date"]
                )

            console.print(table)

        elif args.command == "user-projects":
            projects = manager.user_projects(args.user_id)

            for project in projects:
                console.print(project)

            if not projects:
                console.print("[yellow]No projects found.[/yellow]")

        elif args.command == "add-task":
            task = manager.add_task(args.project_id, args.title)
            console.print(f"[green]Task created: {task}[/green]")

        elif args.command == "list-tasks":
            tasks = manager.list_tasks(args.project_id)

            table = Table(title="Project Tasks")
            table.add_column("ID")
            table.add_column("Title")
            table.add_column("Status")
            table.add_column("Contributors")

            for task in tasks:
                table.add_row(
                    str(task["task_id"]),
                    task["title"],
                    task["status"],
                    ", ".join(map(str, task["assigned_to"]))
                )

            console.print(table)

        elif args.command == "assign-task":
            manager.assign_task(args.task_id, args.user_id)
            console.print("[green]Contributor assigned successfully.[/green]")

        elif args.command == "complete-task":
            manager.complete_task(args.task_id)
            console.print("[green]Task completed.[/green]")

        elif args.command == "update-project":
            manager.update_project(
                args.project_id,
                args.title,
                args.description,
                args.due_date
            )
            console.print("[green]Project updated.[/green]")

        elif args.command == "update-task":
            manager.update_task(args.task_id, args.title)
            console.print("[green]Task updated.[/green]")

    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")


if __name__ == "__main__":
    main()