Project 1: Safe file reader

from pathlib import Path


def read_file(filename):

    path = Path("data") / filename

    try:
        with open(path, "r", encoding="utf-8") as file:
            return file.read()

    except FileNotFoundError:
        return "Error: File not found"

    except PermissionError:
        return "Error: Permission denied"

    except UnicodeDecodeError:
        return "Error: Cannot decode file"

    except OSError as error:
        return f"File error: {error}"


print(read_file("students.txt"))


Project 2: File backup utility

import shutil
from pathlib import Path
from datetime import datetime


def backup_file(filename):

    source = Path("data") / filename
    backup_folder = Path("data") / "backups"

    try:
        if not source.is_file():
            raise FileNotFoundError("Source file missing")

        backup_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S_%f"
        )

        destination = (
            backup_folder
            / f"{source.stem}_{timestamp}{source.suffix}"
        )

        shutil.copy2(source, destination)

        return f"Backup created: {destination}"

    except OSError as error:
        return f"Backup failed: {error}"


print(backup_file("students.txt"))

Project 3: JSON Employee Manager — CRUD

import json
from pathlib import Path


FILE = Path("data/employee_manager.json")


# =====================================
# Load employees
# =====================================

def load_employees():

    if not FILE.exists():
        return []

    try:
        with FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Expected a list of employees")

        return data

    except json.JSONDecodeError as error:
        raise ValueError(
            "Employee file contains invalid JSON"
        ) from error


# =====================================
# Save employees
# =====================================

def save_employees(employees):

    FILE.parent.mkdir(parents=True, exist_ok=True)

    with FILE.open("w", encoding="utf-8") as file:
        json.dump(employees, file, indent=4)


# =====================================
# Add employee
# =====================================

def add_employee(employee_id, name, salary):

    employees = load_employees()

    if any(emp["id"] == employee_id for emp in employees):
        raise ValueError("Employee ID already exists")

    if not name.strip():
        raise ValueError("Name cannot be empty")

    if salary <= 0:
        raise ValueError("Salary must be positive")

    employees.append({
        "id": employee_id,
        "name": name.strip(),
        "salary": salary
    })

    save_employees(employees)

    return "Employee added successfully"


# =====================================
# View employees
# =====================================

def view_employees():

    return load_employees()


# =====================================
# Search employee
# =====================================

def search_employee(employee_id):

    employees = load_employees()

    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    return None


# =====================================
# Update employee
# =====================================

def update_salary(employee_id, new_salary):

    if new_salary <= 0:
        raise ValueError("Salary must be positive")

    employees = load_employees()

    for employee in employees:

        if employee["id"] == employee_id:

            employee["salary"] = new_salary

            save_employees(employees)

            return "Salary updated successfully"

    return "Employee not found"


# =====================================
# Delete employee
# =====================================

def delete_employee(employee_id):

    employees = load_employees()

    updated_employees = [
        employee
        for employee in employees
        if employee["id"] != employee_id
    ]

    if len(updated_employees) == len(employees):
        return "Employee not found"

    save_employees(updated_employees)

    return "Employee deleted successfully"


# =====================================
# Testing operations
# =====================================

if __name__ == "__main__":

    try:
        print(add_employee(101, "Rahul", 35000))
        print(add_employee(102, "Priya", 40000))

        print(view_employees())

        print(search_employee(101))

        print(update_salary(101, 60000))

        print(delete_employee(102))

        print(view_employees())

    except (ValueError, OSError) as error:
        print("Operation failed:", error)

  [
    {
        "id": 101,
        "name": "Rahul",
        "salary": 60000
    }
]


Project 4: CSV to JSON Converter

import csv
import json
from pathlib import Path


def csv_to_json(csv_file, json_file):

    try:
        with open(
            csv_file,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            records = list(csv.DictReader(file))

        # Convert salary from string to integer
        for record in records:
            record["salary"] = int(record["salary"])

        with open(
            json_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(records, file, indent=4)

        return "Conversion successful"

    except FileNotFoundError:
        return "CSV file not found"

    except ValueError as error:
        return f"Invalid data: {error}"

    except OSError as error:
        return f"File operation failed: {error}"


print(
    csv_to_json(
        "data/employees.csv",
        "data/converted_employees.json"
    )
)

Project 5: File organizer by extension

import shutil
from pathlib import Path


def organize_files(folder):

    folder = Path(folder)

    categories = {
        "Images": [".jpg", ".jpeg", ".png", ".webp"],
        "Documents": [".pdf", ".docx", ".txt"],
        "Spreadsheets": [".csv", ".xlsx"],
        "Python": [".py"],
        "JSON": [".json"]
    }

    if not folder.is_dir():
        return "Invalid folder"

    for file in folder.iterdir():

        if not file.is_file():
            continue

        for category, extensions in categories.items():

            if file.suffix.lower() in extensions:

                destination_folder = folder / category

                destination_folder.mkdir(exist_ok=True)

                destination = destination_folder / file.name

                if destination.exists():
                    print(f"Skipped existing file: {file.name}")
                    break

                try:
                    shutil.move(str(file), str(destination))

                    print(f"Moved: {file.name}")

                except OSError as error:
                    print(f"Failed: {error}")

                break

    return "Organization completed"


# Practice only inside a test folder
# organize_files("data/test_files")


