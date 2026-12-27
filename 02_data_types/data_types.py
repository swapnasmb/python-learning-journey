"""
PYTHON DATA TYPES AND DATA STRUCTURES

Topics:
1. Strings
2. Lists
3. Tuples
4. Dictionaries
5. Sets
6. Mutable and Immutable Objects
7. Copying Objects

Practical examples using employee information.
"""


# ==========================================
# 1. STRING
# ==========================================

# Creating a string

name = "  rahul sharma  "

# Removing extra spaces

print("Original:", name)
print("Strip:", name.strip())
print("Left strip:", name.lstrip())
print("Right strip:", name.rstrip())

# Changing case

clean_name = name.strip()

print("Upper:", clean_name.upper())
print("Lower:", clean_name.lower())
print("Title:", clean_name.title())
print("Capitalize:", clean_name.capitalize())

# Accessing characters

language = "Python"

print("First character:", language[0])
print("Last character:", language[-1])

# Slicing

print("First three:", language[:3])
print("Last three:", language[-3:])
print("Reverse:", language[::-1])

# Replacing

role = "Python Intern"

print("Updated role:", role.replace("Intern", "Developer"))

# Splitting

full_name = "Rahul Sharma"

print("Split:", full_name.split())

# Joining

words = ["Python", "Backend", "Developer"]

print("Joined:", " ".join(words))

# Searching

print("Find:", language.find("th"))
print("Count:", language.count("o"))
print("Contains:", "Py" in language)

# Checking string content

print("Alphabet:", language.isalpha())
print("Digit:", "123".isdigit())
print("Alphanumeric:", "Python123".isalnum())

# String formatting

employee = "Rahul"
salary = 30000

print(f"{employee} earns {salary} per month")


# ==========================================
# 2. LIST
# ==========================================

skills = ["Python", "SQL", "Excel"]

print("Original list:", skills)

# Access

print("First skill:", skills[0])
print("Last skill:", skills[-1])

# Add one item at the end

skills.append("Git")

# Add at a specific position

skills.insert(1, "Django")

# Add multiple items

skills.extend(["API", "GitHub"])

print("After adding:", skills)

# Update an item

skills[2] = "MySQL"

print("After updating:", skills)

# Remove by value

skills.remove("Excel")

# Remove last item

removed_skill = skills.pop()

print("Removed:", removed_skill)

# Remove by index

removed_skill = skills.pop(1)

print("Removed:", removed_skill)

# Search

print("Python exists:", "Python" in skills)
print("Python index:", skills.index("Python"))

# Count

print("Python count:", skills.count("Python"))

# Sorting

numbers = [40, 10, 30, 20]

numbers.sort()

print("Ascending:", numbers)

numbers.sort(reverse=True)

print("Descending:", numbers)

# Reverse list in place

numbers.reverse()

print("Reversed:", numbers)

# Length

print("Total skills:", len(skills))

# Loop through list

for skill in skills:
    print("Skill:", skill)

# List comprehension

salaries = [20000, 30000, 45000, 50000]

eligible = [
    salary for salary in salaries
    if salary >= 30000
]

print("Eligible salaries:", eligible)

# Clear all items

temporary_list = [1, 2, 3]
temporary_list.clear()

print("Cleared:", temporary_list)


# ==========================================
# 3. TUPLE
# ==========================================

employee_record = (101, "Rahul", "Developer", 35000)

# Access

print("Employee ID:", employee_record[0])
print("Salary:", employee_record[-1])

# Slicing

print("First two:", employee_record[:2])

# Tuple unpacking

emp_id, emp_name, role, salary = employee_record

print("Name:", emp_name)
print("Role:", role)

# Count and index

numbers = (10, 20, 20, 30)

print("Count of 20:", numbers.count(20))
print("Index of 30:", numbers.index(30))

# Adding by creating a new tuple

skills_tuple = ("Python", "SQL")

skills_tuple = skills_tuple + ("Git",)

print("New tuple:", skills_tuple)

# Removing by creating a new tuple

skills_tuple = tuple(
    skill for skill in skills_tuple
    if skill != "SQL"
)

print("Updated tuple:", skills_tuple)

# Single-element tuple

single_item = ("Python",)

print(type(single_item))


# ==========================================
# 4. DICTIONARY
# ==========================================

employee = {
    "id": 101,
    "name": "Rahul",
    "role": "Developer",
    "salary": 30000
}

# Access using key

print("Name:", employee["name"])

# Safe access

print("Salary:", employee.get("salary"))

# Default value for missing key

print("Department:", employee.get("department", "Not assigned"))

# Add a new key

employee["department"] = "IT"

# Update existing value

employee["salary"] = 35000

# Add or update multiple keys

employee.update({
    "location": "Pune",
    "experience": 1
})

print("Updated employee:", employee)

# All keys

print("Keys:", employee.keys())

# All values

print("Values:", employee.values())

# Key-value pairs

print("Items:", employee.items())

# Check key exists

print("Salary exists:", "salary" in employee)

# Remove using pop

location = employee.pop("location")

print("Removed location:", location)

# Remove last inserted key-value pair

removed_item = employee.popitem()

print("Removed item:", removed_item)

# Delete using del

del employee["department"]

# Loop through dictionary

for key, value in employee.items():
    print(key, value)

# Dictionary comprehension

salaries = {
    "Rahul": 30000,
    "Amit": 45000,
    "Neha": 50000
}

eligible_employees = {
    name: salary
    for name, salary in salaries.items()
    if salary >= 40000
}

print("Eligible employees:", eligible_employees)

# Clear dictionary

temporary_dict = {"a": 1, "b": 2}
temporary_dict.clear()

print("Cleared:", temporary_dict)


# ==========================================
# 5. SET
# ==========================================

skills = {"Python", "SQL", "Git"}

# Add one item

skills.add("Django")

# Add multiple items

skills.update(["API", "Docker"])

print("Updated skills:", skills)

# Remove item

skills.remove("Docker")

# Safe removal if item may not exist

skills.discard("Excel")

print("After removal:", skills)

# Remove an arbitrary item

temporary_set = {10, 20, 30}
removed = temporary_set.pop()

print("Removed item:", removed)

# Set operations

team_a = {"Python", "SQL", "Git"}
team_b = {"Python", "Docker", "Git"}

# Combine unique values

print("Union:", team_a.union(team_b))

# Common values

print("Intersection:", team_a.intersection(team_b))

# Values only in team A

print("Difference:", team_a.difference(team_b))

# Values not shared by both

print(
    "Symmetric difference:",
    team_a.symmetric_difference(team_b)
)

# Remove duplicates

departments = ["IT", "HR", "IT", "Finance", "HR"]

unique_departments = set(departments)

print("Unique departments:", unique_departments)

# Membership check

print("Python exists:", "Python" in skills)

# Clear set

temporary_set.clear()

print("Cleared:", temporary_set)


# ==========================================
# 6. MUTABLE VS IMMUTABLE
# ==========================================

# Mutable: list can be changed

skills = ["Python", "SQL"]

skills[0] = "Java"

print("Modified list:", skills)

# Mutable: dictionary can be changed

employee = {"name": "Rahul"}

employee["name"] = "Amit"

print("Modified dictionary:", employee)

# Immutable: string creates a new value

name = "Rahul"
new_name = name.upper()

print("Original string:", name)
print("New string:", new_name)

# Immutable: tuple creates a new tuple

numbers = (10, 20)
new_numbers = numbers + (30,)

print("Original tuple:", numbers)
print("New tuple:", new_numbers)


# ==========================================
# 7. ASSIGNMENT VS COPYING
# ==========================================

# Assignment: both names refer to the same list

original = ["Python", "SQL"]

assigned = original

assigned.append("Git")

print("Original after assignment:", original)
print("Assigned:", assigned)

# Copy: separate outer list

original = ["Python", "SQL"]

copied = original.copy()

copied.append("Git")

print("Original after copy:", original)
print("Copied:", copied)

# Check object identity

print("Same object:", original is copied)
