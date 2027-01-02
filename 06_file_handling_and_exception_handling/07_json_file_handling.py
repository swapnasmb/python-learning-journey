import json

FILE = "data/employees.json"


# =====================================
# 1. Python dictionary to JSON string
# =====================================

employee = {
    "id": 101,
    "name": "Rahul",
    "salary": 35000,
    "active": True,
    "skills": ["Python", "SQL"]
}

json_string = json.dumps(employee, indent=4)

print(json_string)
print(type(json_string))


# =====================================
# 2. JSON string to Python dictionary
# =====================================

data = json.loads(json_string)

print(data["name"])
print(data["skills"])
print(type(data))


# =====================================
# 3. Write JSON into file
# =====================================

with open(FILE, "w", encoding="utf-8") as file:
    json.dump(employee, file, indent=4)


# =====================================
# 4. Read JSON from file
# =====================================

with open(FILE, "r", encoding="utf-8") as file:
    employee = json.load(file)

print(employee)
print(employee["name"])


# =====================================
# 5. Access nested JSON data
# =====================================

company = {
    "name": "ABC Technology",
    "employees": [
        {
            "name": "Rahul",
            "department": "IT",
            "skills": ["Python", "Django"]
        },
        {
            "name": "Priya",
            "department": "HR",
            "skills": ["Excel", "SQL"]
        }
    ]
}

print(company["employees"][0]["name"])
print(company["employees"][0]["skills"][0])

for employee in company["employees"]:
    print(employee["name"])


# =====================================
# 6. Write multiple records
# =====================================

employees = [
    {"id": 101, "name": "Rahul", "salary": 35000},
    {"id": 102, "name": "Priya", "salary": 40000},
    {"id": 103, "name": "Amit", "salary": 45000}
]

with open(FILE, "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)


# =====================================
# 7. Add new record
# =====================================

with open(FILE, "r", encoding="utf-8") as file:
    employees = json.load(file)

employees.append({
    "id": 104,
    "name": "Neha",
    "salary": 50000
})

with open(FILE, "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)


# =====================================
# 8. Update existing record
# =====================================

with open(FILE, "r", encoding="utf-8") as file:
    employees = json.load(file)

for employee in employees:
    if employee["id"] == 101:
        employee["salary"] = 60000

with open(FILE, "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)


# =====================================
# 9. Remove record
# =====================================

with open(FILE, "r", encoding="utf-8") as file:
    employees = json.load(file)

employees = [
    employee
    for employee in employees
    if employee["id"] != 103
]

with open(FILE, "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)


# =====================================
# 10. Filter JSON records
# =====================================

with open(FILE, "r", encoding="utf-8") as file:
    employees = json.load(file)

high_salary = [
    employee
    for employee in employees
    if employee["salary"] >= 40000
]

print(high_salary)


# =====================================
# 11. Sort JSON records
# =====================================

employees.sort(
    key=lambda employee: employee["salary"],
    reverse=True
)

print(employees)


# =====================================
# 12. Handling invalid JSON
# =====================================

invalid_json = '{"name": "Rahul",}'

try:
    data = json.loads(invalid_json)

except json.JSONDecodeError as error:
    print("Invalid JSON:", error)


# =====================================
# 13. Handling missing JSON keys
# =====================================

employee = {"name": "Rahul"}

print(employee.get("salary", 0))


# =====================================
# 14. Pretty print JSON
# =====================================

print(json.dumps(company, indent=4))
