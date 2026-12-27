"""
Practical Employee Management Functions
"""


# 1. Add employee

def add_employee(employees, employee):

    for existing in employees:

        if existing["id"] == employee["id"]:
            return False

    employees.append(employee)

    return True


# 2. Search employee

def search_employee(employees, employee_id):

    for employee in employees:

        if employee["id"] == employee_id:
            return employee

    return None


# 3. Update salary

def update_salary(employees, employee_id, salary):

    if salary < 0:
        return False

    employee = search_employee(employees, employee_id)

    if employee is None:
        return False

    employee["salary"] = salary

    return True


# 4. Remove employee

def remove_employee(employees, employee_id):

    employee = search_employee(employees, employee_id)

    if employee is None:
        return False

    employees.remove(employee)

    return True


# 5. Filter employees

def filter_salary(employees, minimum_salary):

    return [
        employee
        for employee in employees
        if employee["salary"] >= minimum_salary
    ]


# 6. Calculate average salary

def average_salary(employees):

    if not employees:
        return 0

    total = sum(
        employee["salary"]
        for employee in employees
    )

    return total / len(employees)


# 7. Find highest salary

def highest_salary(employees):

    return max(
        employees,
        key=lambda employee: employee["salary"],
        default=None
    )


# 8. Sort employees

def sort_employees(employees):

    return sorted(
        employees,
        key=lambda employee: employee["salary"],
        reverse=True
    )


# 9. Validate employee

def validate_employee(employee):

    required = {"id", "name", "salary"}

    return (
        required.issubset(employee)
        and isinstance(employee["salary"], (int, float))
        and employee["salary"] >= 0
    )


# 10. Display employees

def display_employees(employees):

    for employee in employees:

        print(
            employee["id"],
            employee["name"],
            employee["salary"]
        )


# 11. Test functions

if __name__ == "__main__":

    employees = []

    new_employees = [
        {"id": 101, "name": "Rahul", "salary": 30000},
        {"id": 102, "name": "Neha", "salary": 45000},
        {"id": 103, "name": "Amit", "salary": 35000}
    ]

    for employee in new_employees:

        if validate_employee(employee):

            add_employee(employees, employee)

    print("All employees:")
    display_employees(employees)

    print("Search:", search_employee(employees, 102))

    update_salary(employees, 101, 50000)

    print("Filtered:", filter_salary(employees, 35000))

    print("Average:", average_salary(employees))

    print("Highest:", highest_salary(employees))

    print("Sorted:", sort_employees(employees))

    remove_employee(employees, 103)

    print("Remaining employees:")
    display_employees(employees)
