"""
For Loops and Iteration in Python
"""


# 1. Iterate through a list

skills = ["Python", "SQL", "Git"]

for skill in skills:
    print(skill)


# 2. Iterate through a string

language = "Python"

for character in language:
    print(character)


# 3. Iterate through a tuple

employee = (101, "Rahul", "Developer")

for value in employee:
    print(value)


# 4. Iterate through a set

departments = {"IT", "HR", "Finance"}

for department in departments:
    print(department)


# 5. Iterate through a dictionary

employee = {
    "name": "Rahul",
    "salary": 35000,
    "department": "IT"
}

# Keys

for key in employee:
    print(key)

# Values

for value in employee.values():
    print(value)

# Keys and values

for key, value in employee.items():
    print(key, value)


# 6. Range types

# range(stop)

for number in range(5):
    print(number)

# range(start, stop)

for number in range(1, 6):
    print(number)

# range(start, stop, step)

for number in range(2, 11, 2):
    print(number)

# Reverse range

for number in range(10, 0, -1):
    print(number)


# 7. Reverse iteration

skills = ["Python", "SQL", "Git"]

for skill in reversed(skills):
    print(skill)


# 8. Enumerate

skills = ["Python", "SQL", "Git"]

for index, skill in enumerate(skills):
    print(index, skill)

# Starting index from 1

for index, skill in enumerate(skills, start=1):
    print(index, skill)


# 9. Zip

names = ["Rahul", "Neha", "Amit"]
salaries = [30000, 40000, 50000]

for name, salary in zip(names, salaries):
    print(name, salary)


# 10. Add items using a loop

numbers = [10, 20, 30]
updated_numbers = []

for number in numbers:
    updated_numbers.append(number + 5)

print(updated_numbers)


# 11. Remove items using a loop

skills = ["Python", "Excel", "SQL", "Excel"]

for skill in skills.copy():

    if skill == "Excel":
        skills.remove(skill)

print(skills)


# 12. Update list items

salaries = [20000, 30000, 40000]

for index, salary in enumerate(salaries):

    salaries[index] = salary + 5000

print(salaries)


# 13. Search an item

skills = ["Python", "SQL", "Git"]

search_skill = "SQL"

for skill in skills:

    if skill == search_skill:
        print("Skill found:", skill)
        break

else:
    print("Skill not found")


# 14. Filter data

salaries = [20000, 35000, 45000, 50000]

eligible = []

for salary in salaries:

    if salary >= 35000:
        eligible.append(salary)

print(eligible)


# 15. Count matching items

salaries = [20000, 35000, 45000, 50000]

count = 0

for salary in salaries:

    if salary >= 35000:
        count += 1

print("Eligible count:", count)


# 16. Calculate total and average

sales = [1000, 2500, 3000, 1500]

total = 0

for amount in sales:
    total += amount

average = total / len(sales)

print("Total:", total)
print("Average:", average)


# 17. Create dictionary using loop

names = ["Rahul", "Neha", "Amit"]
salaries = [30000, 40000, 50000]

employee_salary = {}

for name, salary in zip(names, salaries):

    employee_salary[name] = salary

print(employee_salary)


# 18. Sorted iteration

numbers = [40, 10, 30, 20]

for number in sorted(numbers):
    print(number)
