"""
While Loops in Python
"""


# 1. Incrementing loop

count = 1

while count <= 5:

    print(count)
    count += 1


# 2. Decrementing loop

count = 5

while count >= 1:

    print(count)
    count -= 1


# 3. Even numbers

number = 2

while number <= 10:

    print(number)
    number += 2


# 4. Odd numbers

number = 1

while number <= 10:

    print(number)
    number += 2


# 5. Accumulator

number = 1
total = 0

while number <= 10:

    total += number
    number += 1

print("Total:", total)


# 6. Factorial

number = 5
factorial = 1

while number > 0:

    factorial *= number
    number -= 1

print("Factorial:", factorial)


# 7. Reverse number

number = 12345
reverse = 0

while number > 0:

    digit = number % 10

    reverse = reverse * 10 + digit

    number //= 10

print("Reverse:", reverse)


# 8. Count digits

number = 12345
count = 0

while number > 0:

    count += 1
    number //= 10

print("Digit count:", count)


# 9. Fibonacci sequence

a = 0
b = 1
count = 0

while count < 10:

    print(a)

    a, b = b, a + b

    count += 1


# 10. Input validation

while True:

    try:
        number = int(input("Enter positive number: "))

    except ValueError:
        print("Enter a valid integer")
        continue

    if number > 0:
        print("Valid:", number)
        break

    print("Number must be positive")


# 11. Sentinel-controlled loop

while True:

    command = input("Enter command or exit: ")

    if command.lower() == "exit":
        break

    print("Command:", command)


# 12. Remove all items

tasks = ["Task 1", "Task 2", "Task 3"]

while tasks:

    completed = tasks.pop()

    print("Completed:", completed)

print("Remaining:", tasks)


# 13. Add items

skills = []
count = 0

while count < 3:

    skill = input("Enter skill: ")

    skills.append(skill)

    count += 1

print(skills)


# 14. Search using while

skills = ["Python", "SQL", "Git"]

index = 0
found = False

while index < len(skills):

    if skills[index] == "SQL":

        found = True
        break

    index += 1

if found:
    print("Found at index:", index)


# 15. While-else

number = 1

while number <= 5:

    print(number)

    number += 1

else:

    print("Loop completed successfully")


# 16. Limited login attempts

correct_password = "python123"
attempts = 0
max_attempts = 3

while attempts < max_attempts:

    password = input("Enter password: ")

    if password == correct_password:

        print("Login successful")
        break

    attempts += 1

else:

    print("Maximum attempts reached")
