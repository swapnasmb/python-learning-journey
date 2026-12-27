"""
Nested Loops in Python
"""


# 1. For inside for

for row in range(3):

    for column in range(3):

        print(row, column)


# 2. While inside while

row = 1

while row <= 3:

    column = 1

    while column <= 3:

        print(row, column)

        column += 1

    row += 1


# 3. For inside while

row = 1

while row <= 3:

    for column in range(1, 4):

        print(row, column)

    row += 1


# 4. While inside for

for row in range(3):

    column = 1

    while column <= 3:

        print(row, column)

        column += 1


# 5. Matrix traversal

matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

for row in matrix:

    for value in row:

        print(value, end=" ")

    print()


# 6. Matrix total

total = 0

for row in matrix:

    for value in row:

        total += value

print("Matrix total:", total)


# 7. Multiplication table

for number in range(1, 4):

    for multiplier in range(1, 6):

        print(number, "x", multiplier, "=", number * multiplier)


# 8. Star pattern

for row in range(1, 6):

    for column in range(row):

        print("*", end=" ")

    print()


# 9. Number pattern

for row in range(1, 6):

    for column in range(1, row + 1):

        print(column, end=" ")

    print()


# 10. Duplicate detection

numbers = [10, 20, 30, 20, 40]

duplicates = set()

for i in range(len(numbers)):

    for j in range(i + 1, len(numbers)):

        if numbers[i] == numbers[j]:

            duplicates.add(numbers[i])

print("Duplicates:", duplicates)


# 11. Employee and skill combinations

employees = ["Rahul", "Neha", "Amit"]

skills = ["Python", "SQL"]

for employee in employees:

    for skill in skills:

        print(employee, skill)


# 12. Time complexity example

numbers = [1, 2, 3, 4]

# Single loop: O(n)

for number in numbers:

    print(number)

# Two full nested loops: O(n²)

for first in numbers:

    for second in numbers:

        print(first, second)
