"""
Types of Parameters and Arguments
"""


# 1. Positional arguments

def employee(name, salary):
    print(name, salary)


employee("Rahul", 35000)


# 2. Keyword arguments

employee(
    salary=35000,
    name="Rahul"
)


# 3. Default arguments

def calculate_salary(basic, bonus=0):
    return basic + bonus


print(calculate_salary(30000))
print(calculate_salary(30000, 5000))


# 4. Positional-only parameters

def calculate_total(price, quantity, /):
    return price * quantity


print(calculate_total(500, 3))


# 5. Keyword-only parameters

def employee_profile(name, *, salary, role):
    return {
        "name": name,
        "salary": salary,
        "role": role
    }


print(
    employee_profile(
        "Rahul",
        salary=35000,
        role="Developer"
    )
)


# 6. Combined parameter types

def create_order(
    product,
    /,
    quantity=1,
    *,
    discount=0
):

    total = product * quantity

    return total - total * discount / 100


print(create_order(500, 3, discount=10))


# 7. Mutable default argument problem

def add_skill_wrong(skill, skills=[]):
    skills.append(skill)
    return skills


print(add_skill_wrong("Python"))
print(add_skill_wrong("SQL"))


# 8. Correct approach

def add_skill(skill, skills=None):

    if skills is None:
        skills = []

    skills.append(skill)

    return skills


print(add_skill("Python"))
print(add_skill("SQL"))
