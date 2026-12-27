"""
Lambda and Higher-Order Functions
"""

from functools import reduce


# 1. Basic lambda

square = lambda number: number ** 2

print(square(5))


# 2. Multiple arguments

add = lambda a, b: a + b

print(add(10, 20))


# 3. Conditional lambda

check_salary = lambda salary: (
    "Eligible" if salary >= 30000 else "Not eligible"
)

print(check_salary(35000))


# 4. Map

salaries = [20000, 30000, 40000]

increased = list(
    map(lambda salary: salary * 1.10, salaries)
)

print(increased)


# 5. Filter

eligible = list(
    filter(lambda salary: salary >= 30000, salaries)
)

print(eligible)


# 6. Reduce

total = reduce(
    lambda a, b: a + b,
    salaries,
    0
)

print(total)


# 7. Sorted with key

employees = [
    {"name": "Rahul", "salary": 35000},
    {"name": "Neha", "salary": 50000},
    {"name": "Amit", "salary": 30000}
]

sorted_employees = sorted(
    employees,
    key=lambda employee: employee["salary"]
)

print(sorted_employees)


# 8. Sort descending

sorted_employees = sorted(
    employees,
    key=lambda employee: employee["salary"],
    reverse=True
)

print(sorted_employees)


# 9. Higher-order function

def apply_operation(number, operation):

    return operation(number)


print(apply_operation(5, lambda x: x * 2))


# 10. Equivalent list comprehension

increased = [
    salary * 1.10
    for salary in salaries
]

eligible = [
    salary
    for salary in salaries
    if salary >= 30000
]

print(increased)
print(eligible)
