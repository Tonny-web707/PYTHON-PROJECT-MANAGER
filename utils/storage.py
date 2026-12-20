import json
import os


DATABASE_FILE = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "data",
    "database.json"
)


def load_data():
    """Load application data from JSON."""

    try:
        with open(DATABASE_FILE, "r") as file:
            data = json.load(file)

            for key in ("users", "projects", "tasks"):
                if key not in data or not isinstance(data[key], list):
                    raise ValueError(f"Invalid database section: {key}")

            return data

    except FileNotFoundError:
        return {"users": [], "projects": [], "tasks": []}

    except json.JSONDecodeError:
        print("Database file is corrupted. Starting with empty data.")
        return {"users": [], "projects": [], "tasks": []}


def save_data(data):
    """Save application data to JSON."""

    os.makedirs(os.path.dirname(DATABASE_FILE), exist_ok=True)

    with open(DATABASE_FILE, "w") as file:
        json.dump(data, file, indent=4)