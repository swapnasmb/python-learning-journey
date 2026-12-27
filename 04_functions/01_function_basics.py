"""
Python Function Basics
"""


# 1. Define and call

def greet():
    print("Welcome to Python")


greet()


# 2. Function with parameter

def greet_employee(name):
    print(f"Welcome, {name}")


greet_employee("Rahul")


# 3. Multiple parameters

def employee_details(name, role, salary):
    print("Name:", name)
    print("Role:", role)
    print("Salary:", salary)


employee_details("Rahul", "Developer", 35000)


# 4. Function with return

def calculate_total(price, quantity):
    return price * quantity


total = calculate_total(500, 3)

print("Total:", total)


# 5. Reusable function

def calculate_discount(price, discount):
    return price - (price * discount / 100)


print(calculate_discount(1000, 10))
print(calculate_discount(2500, 20))


# 6. Function without explicit return

def display_message():
    print("Processing completed")


result = display_message()

print(result)  # None


# 7. Docstring

def calculate_salary(basic, bonus):
    """Return total salary including bonus."""
    return basic + bonus


print(calculate_salary(30000, 5000))
print(calculate_salary.__doc__)


# 8. Type hints

def calculate_bonus(
    salary: float,
    percentage: float
) -> float:

    return salary * percentage / 100


print(calculate_bonus(40000, 10))
