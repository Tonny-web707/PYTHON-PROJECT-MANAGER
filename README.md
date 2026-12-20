Python Management CLI Tool

Project Overview

Python Project Management CLI Tool is a command-line application designed to help administrators manage users, projects and tasks.

The system supports multiple users, project ownership, task assignment, project updates and task completion.

Features

Create and list users.

Create and manage projects.

Assign projects to users.

Create tasks under projects.

Assign multiple contributors to tasks.

Mark tasks as completed.

Update project and task information.

Persist application data using JSON.

Display formatted information using Rich.

Modular object-oriented architecture.

Technologies Used

Python 3.10+

Pipenv

Argparse

JSON

Rich

Pytest

Git and GitHub

Installation

Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL
cd PYTHON-PROJECT-MANAGEMENT-CLI

Install dependencies:

pipenv install --dev

Running the Application

Display available commands:

pipenv run python main.py --help

Create a user:

pipenv run python main.py add-user --name "Alex" --email "alex@gmail.com"

List users:

pipenv run python main.py list-users

Create a project:

pipenv run python main.py add-project --user-id 1 --title "CLI Tool" --description "Python project" --due-date "2027-01-30"

Create a task:

pipenv run python main.py add-task --project-id 1 --title "Build database"

Complete a task:

pipenv run python main.py complete-task --task-id 1

Running Tests

pipenv run pytest -v

Data Storage

Application information is stored in data/database.json.

The JSON database maintains user, project and task records.

Project Structure

models/: Object-oriented class definitions.

services/: Application business logic.

utils/: JSON storage utilities.

data/: Persistent application database.

tests/: Automated unit tests.

main.py: Command-line application entry point.

Author

Ndegwa Mwangi