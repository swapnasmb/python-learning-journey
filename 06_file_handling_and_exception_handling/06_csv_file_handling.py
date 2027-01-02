name,department,salary
Rahul,IT,35000
Priya,HR,40000
Amit,Finance,45000
Neha,IT,50000

import csv

FILE = "data/employees.csv"


# =====================================
# 1. Write CSV using writer()
# =====================================

employees = [
    ["name", "department", "salary"],
    ["Rahul", "IT", 35000],
    ["Priya", "HR", 40000],
    ["Amit", "Finance", 45000],
    ["Neha", "IT", 50000]
]

with open(FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerows(employees)


# =====================================
# 2. Read CSV using reader()
# =====================================

with open(FILE, "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)


# =====================================
# 3. Skip header
# =====================================

with open(FILE, "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    header = next(reader)

    print("Columns:", header)

    for row in reader:
        print(row)


# =====================================
# 4. Read using DictReader
# =====================================

with open(FILE, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for employee in reader:
        print(employee["name"])
        print(employee["department"])
        print(int(employee["salary"]))


# =====================================
# 5. Write using DictWriter
# =====================================

employees = [
    {"name": "Rahul", "department": "IT", "salary": 35000},
    {"name": "Priya", "department": "HR", "salary": 40000}
]

with open(
    "data/dict_employees.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    columns = ["name", "department", "salary"]

    writer = csv.DictWriter(file, fieldnames=columns)

    writer.writeheader()
    writer.writerows(employees)


# =====================================
# 6. Append new employee
# =====================================

with open(FILE, "a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["Rohit", "IT", 55000])


# =====================================
# 7. Filter records
# =====================================

with open(FILE, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for employee in reader:
        if employee["department"] == "IT":
            print(employee)


# =====================================
# 8. Calculate total and average salary
# =====================================

with open(FILE, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    salaries = [
        int(employee["salary"])
        for employee in reader
    ]

if salaries:
    print("Total:", sum(salaries))
    print("Average:", sum(salaries) / len(salaries))
    print("Maximum:", max(salaries))
    print("Minimum:", min(salaries))


# =====================================
# 9. Sort records
# =====================================

with open(FILE, "r", newline="", encoding="utf-8") as file:
    employees = list(csv.DictReader(file))

employees.sort(
    key=lambda employee: int(employee["salary"]),
    reverse=True
)

for employee in employees:
    print(employee)


# =====================================
# 10. Update employee salary
# =====================================

for employee in employees:
    if employee["name"] == "Rahul":
        employee["salary"] = 60000

with open(FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["name", "department", "salary"]
    )

    writer.writeheader()
    writer.writerows(employees)


# =====================================
# 11. Remove employee
# =====================================

with open(FILE, "r", newline="", encoding="utf-8") as file:
    employees = list(csv.DictReader(file))

employees = [
    employee
    for employee in employees
    if employee["name"] != "Amit"
]

with open(FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["name", "department", "salary"]
    )

    writer.writeheader()
    writer.writerows(employees)


# =====================================
# 12. Search employee
# =====================================

with open(FILE, "r", newline="", encoding="utf-8") as file:
    employees = list(csv.DictReader(file))

search_name = "Priya"

for employee in employees:
    if employee["name"].lower() == search_name.lower():
        print("Found:", employee)
        break
else:
    print("Employee not found")
