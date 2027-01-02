# =====================================
# 1. Preparing sample data
# =====================================

with open("data/students.txt", "w", encoding="utf-8") as file:
    file.write("Rahul\n")
    file.write("Priya\n")
    file.write("Amit\n")
    file.write("Neha\n")


# =====================================
# 2. read() - Read entire file
# =====================================

with open("data/students.txt", "r", encoding="utf-8") as file:
    print(file.read())


# =====================================
# 3. read(size) - Read limited characters
# =====================================

with open("data/students.txt", "r", encoding="utf-8") as file:
    print(file.read(5))

# Rahul


# =====================================
# 4. readline() - Read one line
# =====================================

with open("data/students.txt", "r", encoding="utf-8") as file:
    print(file.readline())
    print(file.readline())


# =====================================
# 5. readlines() - List of all lines
# =====================================

with open("data/students.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

    print(lines)
    print(type(lines))

# ['Rahul\n', 'Priya\n', 'Amit\n', 'Neha\n']


# =====================================
# 6. Reading using loop
# =====================================

with open("data/students.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())


# =====================================
# 7. Reading with line numbers
# =====================================

with open("data/students.txt", "r", encoding="utf-8") as file:
    for index, line in enumerate(file, start=1):
        print(index, line.strip())


# =====================================
# 8. Reading file as list without \n
# =====================================

with open("data/students.txt", "r", encoding="utf-8") as file:
    students = [line.strip() for line in file]

print(students)


# =====================================
# 9. Reading file as string
# =====================================

with open("data/students.txt", "r", encoding="utf-8") as file:
    students = file.read().splitlines()

print(students)

# =====================================
# 10. write() - Write string
# =====================================

with open("data/skills.txt", "w", encoding="utf-8") as file:
    file.write("Python\n")
    file.write("Django\n")
    file.write("SQL\n")


# =====================================
# 11. writelines() - Write iterable
# =====================================

skills = [
    "Python\n",
    "Django\n",
    "SQL\n",
    "Git\n"
]

with open("data/skills.txt", "w", encoding="utf-8") as file:
    file.writelines(skills)


# =====================================
# 12. writelines without manual \n
# =====================================

skills = ["Python", "Django", "SQL", "Git"]

with open("data/skills.txt", "w", encoding="utf-8") as file:
    file.writelines(f"{skill}\n" for skill in skills)


# =====================================
# 13. Append new data
# =====================================

with open("data/skills.txt", "a", encoding="utf-8") as file:
    file.write("Docker\n")


# =====================================
# 14. Writing formatted data
# =====================================

name = "Rahul"
role = "Python Developer"
salary = 35000

with open("data/employee.txt", "w", encoding="utf-8") as file:
    file.write(f"Name: {name}\n")
    file.write(f"Role: {role}\n")
    file.write(f"Salary: {salary}\n")


# =====================================
# 15. Writing multiple records
# =====================================

employees = [
    ("Rahul", 35000),
    ("Priya", 40000),
    ("Amit", 30000)
]

with open("data/employees.txt", "w", encoding="utf-8") as file:
    for name, salary in employees:
        file.write(f"{name},{salary}\n")


# =====================================
# 16. Reading employee records
# =====================================

with open("data/employees.txt", "r", encoding="utf-8") as file:
    for line in file:
        name, salary = line.strip().split(",")

        print(name, int(salary))


# =====================================
# 17. Counting lines
# =====================================

with open("data/students.txt", "r", encoding="utf-8") as file:
    line_count = sum(1 for line in file)

print("Total lines:", line_count)


# =====================================
# 18. Counting words and characters
# =====================================

with open("data/students.txt", "r", encoding="utf-8") as file:
    content = file.read()

print("Words:", len(content.split()))
print("Characters:", len(content))


# =====================================
# 19. Searching inside a file
# =====================================

search_name = "Priya"

with open("data/students.txt", "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, 1):
        if search_name.lower() in line.lower():
            print(f"Found on line {line_number}")


# =====================================
# 20. Removing blank lines
# =====================================

with open("data/students.txt", "r", encoding="utf-8") as file:
    lines = [line for line in file if line.strip()]

with open("data/students.txt", "w", encoding="utf-8") as file:
    file.writelines(lines)
