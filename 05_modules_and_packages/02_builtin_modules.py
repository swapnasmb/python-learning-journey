# =====================================
# 1. Math module
# =====================================

import math

print(math.sqrt(49))       # Square root
print(math.ceil(4.2))      # Round upward
print(math.floor(4.9))     # Round downward
print(math.factorial(5))  # Factorial
print(math.gcd(12, 18))   # Greatest common divisor
print(math.pi)


# =====================================
# 2. Random module
# =====================================

import random

# Random integer
print(random.randint(1, 10))

# Random floating-point number
print(random.random())

# Random selection
names = ["Amit", "Rahul", "Priya"]

print(random.choice(names))

# Multiple random selections
print(random.choices(names, k=2))

# Shuffle original list
random.shuffle(names)

print(names)

# Random sample without repetition
print(random.sample(names, 2))


# =====================================
# 3. Datetime module
# =====================================

import datetime

today = datetime.date.today()
current_time = datetime.datetime.now()

print(today)
print(current_time)
print(today.year)
print(today.month)
print(today.day)

# Custom date
joining_date = datetime.date(2026, 1, 15)

print(joining_date)

# Date formatting
print(current_time.strftime("%d-%m-%Y"))

# Date difference
difference = today - joining_date

print(difference.days)


# =====================================
# 4. Time module
# =====================================

import time

print(time.time())

print("Processing...")

time.sleep(1)

print("Completed")


# =====================================
# 5. OS module
# =====================================

import os

# Current working directory
print(os.getcwd())

# List files and folders
print(os.listdir())

# Operating system name
print(os.name)

# Join paths safely
file_path = os.path.join("data", "report.csv")

print(file_path)

# Check whether path exists
print(os.path.exists("data"))


# =====================================
# 6. JSON module
# =====================================

import json

employee = {
    "name": "Rahul",
    "salary": 35000,
    "skills": ["Python", "SQL"]
}

# Dictionary to JSON string
json_data = json.dumps(employee, indent=4)

print(json_data)

# JSON string to dictionary
python_data = json.loads(json_data)

print(python_data["name"])


# =====================================
# 7. Collections module
# =====================================

from collections import Counter, defaultdict

numbers = [10, 20, 10, 30, 20, 10]

# Count frequency
print(Counter(numbers))

# Default dictionary
department = defaultdict(list)

department["IT"].append("Rahul")
department["IT"].append("Priya")

print(department)


# =====================================
# 8. Statistics module
# =====================================

import statistics

marks = [65, 70, 80, 90, 95]

print(statistics.mean(marks))
print(statistics.median(marks))
print(statistics.stdev(marks))


# =====================================
# 9. Sys module
# =====================================

import sys

print(sys.version)
print(sys.executable)
print(sys.platform)


# =====================================
# 10. pathlib module
# =====================================

from pathlib import Path

path = Path("data") / "report.csv"

print(path)
print(path.name)
print(path.suffix)
print(path.stem)
print(path.exists())
