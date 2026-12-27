"""
Variable Length Arguments
"""


# 1. *args

def calculate_total(*numbers):

    return sum(numbers)


print(calculate_total(10, 20))
print(calculate_total(10, 20, 30, 40))


# 2. Iterate through args

def display_skills(*skills):

    for skill in skills:
        print(skill)


display_skills("Python", "SQL", "Git")


# 3. Regular parameter with args

def employee_skills(name, *skills):

    print("Employee:", name)

    for skill in skills:
        print(skill)


employee_skills("Rahul", "Python", "SQL")


# 4. **kwargs

def employee_details(**details):

    for key, value in details.items():
        print(key, value)


employee_details(
    name="Rahul",
    role="Developer",
    salary=35000
)


# 5. Regular parameter with kwargs

def employee_profile(name, **details):

    result = {"name": name}

    result.update(details)

    return result


print(
    employee_profile(
        "Rahul",
        role="Developer",
        salary=35000
    )
)


# 6. Combine args and kwargs

def process_employee(name, *skills, **details):

    return {
        "name": name,
        "skills": list(skills),
        **details
    }


print(
    process_employee(
        "Rahul",
        "Python",
        "SQL",
        role="Developer",
        salary=35000
    )
)


# 7. Unpack list into function

def calculate_total(a, b, c):

    return a + b + c


numbers = [10, 20, 30]

print(calculate_total(*numbers))


# 8. Unpack dictionary into function

def create_employee(name, salary):

    return {
        "name": name,
        "salary": salary
    }


employee = {
    "name": "Rahul",
    "salary": 35000
}

print(create_employee(**employee))


# 9. Unpack collections

numbers = [10, 20, 30, 40]

first, *middle, last = numbers

print(first)
print(middle)
print(last)
