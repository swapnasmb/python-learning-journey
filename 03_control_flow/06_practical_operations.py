"""
Practical Data Operations Using Control Flow
"""


# 1. ADD RECORDS

employees = []

new_employees = [
    {"id": 101, "name": "Rahul", "salary": 30000},
    {"id": 102, "name": "Neha", "salary": 45000},
    {"id": 103, "name": "Amit", "salary": 35000}
]

for employee in new_employees:

    employees.append(employee)

print("Added:", employees)


# 2. ADD WITHOUT DUPLICATE ID

new_employee = {
    "id": 104,
    "name": "Priya",
    "salary": 40000
}

exists = False

for employee in employees:

    if employee["id"] == new_employee["id"]:

        exists = True
        break

if not exists:

    employees.append(new_employee)

print("Employees:", employees)


# 3. REMOVE RECORD BY ID

remove_id = 102

for employee in employees.copy():

    if employee["id"] == remove_id:

        employees.remove(employee)
        break

print("After removal:", employees)


# 4. REMOVE ALL INVALID RECORDS

salaries = [25000, 0, 35000, -5000, 40000]

valid_salaries = []

for salary in salaries:

    if salary > 0:

        valid_salaries.append(salary)

print("Valid salaries:", valid_salaries)


# 5. UPDATE RECORD

update_id = 101

for employee in employees:

    if employee["id"] == update_id:

        employee["salary"] = 50000
        break

print("Updated:", employees)


# 6. SEARCH RECORD

search_id = 103

for employee in employees:

    if employee["id"] == search_id:

        print("Found:", employee)
        break

else:

    print("Employee not found")


# 7. FILTER RECORDS

high_salary = []

for employee in employees:

    if employee["salary"] >= 35000:

        high_salary.append(employee)

print("High salary:", high_salary)


# 8. COUNT RECORDS

count = 0

for employee in employees:

    if employee["salary"] >= 35000:

        count += 1

print("Eligible count:", count)


# 9. TOTAL AND AVERAGE

total = 0

for employee in employees:

    total += employee["salary"]

if employees:

    average = total / len(employees)

    print("Total:", total)
    print("Average:", average)


# 10. FIND MAXIMUM SALARY

if employees:

    highest = employees[0]

    for employee in employees:

        if employee["salary"] > highest["salary"]:

            highest = employee

    print("Highest salary:", highest)


# 11. FIND MINIMUM SALARY

if employees:

    lowest = employees[0]

    for employee in employees:

        if employee["salary"] < lowest["salary"]:

            lowest = employee

    print("Lowest salary:", lowest)


# 12. INCREASE SALARY BY 10%

for employee in employees:

    employee["salary"] *= 1.10

print("After increment:", employees)


# 13. REMOVE DUPLICATES

numbers = [10, 20, 10, 30, 20, 40]

unique_numbers = []

for number in numbers:

    if number not in unique_numbers:

        unique_numbers.append(number)

print("Unique numbers:", unique_numbers)


# 14. COUNT FREQUENCY

skills = [
    "Python", "SQL", "Python",
    "Git", "SQL", "Python"
]

frequency = {}

for skill in skills:

    if skill in frequency:

        frequency[skill] += 1

    else:

        frequency[skill] = 1

print("Frequency:", frequency)


# 15. MERGE TWO LISTS

list1 = [10, 20, 30]
list2 = [40, 50, 60]

merged = []

for number in list1:

    merged.append(number)

for number in list2:

    merged.append(number)

print("Merged:", merged)


# 16. SEPARATE EVEN AND ODD

numbers = [10, 15, 20, 25, 30]

even = []
odd = []

for number in numbers:

    if number % 2 == 0:

        even.append(number)

    else:

        odd.append(number)

print("Even:", even)
print("Odd:", odd)


# 17. REVERSE LIST WITHOUT REVERSE()

numbers = [10, 20, 30, 40]

reversed_numbers = []

for number in numbers:

    reversed_numbers.insert(0, number)

print("Reversed:", reversed_numbers)


# 18. VALIDATE EMPLOYEE RECORD

employee = {
    "id": 101,
    "name": "Rahul",
    "salary": 35000
}

required_keys = ["id", "name", "salary"]

is_valid = True

for key in required_keys:

    if key not in employee:

        is_valid = False
        break

if is_valid:

    print("Valid record")

else:

    print("Missing required fields")


# 19. CLEAN STRING DATA

names = [
    " rahul ",
    "NEHA",
    " amit ",
    "PRIYA"
]

clean_names = []

for name in names:

    clean_names.append(name.strip().title())

print("Clean names:", clean_names)


# 20. BASIC INVENTORY MANAGEMENT

inventory = {
    "Laptop": 10,
    "Mouse": 25,
    "Keyboard": 15
}

# Add product

inventory["Monitor"] = 5

# Update stock

inventory["Laptop"] += 3

# Remove product

inventory.pop("Mouse", None)

# Display inventory

for product, quantity in inventory.items():

    print(product, quantity)
