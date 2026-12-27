"""
Loop Control Statements
"""


# 1. Break

for number in range(1, 11):

    if number == 6:
        break

    print(number)


# 2. Continue

for number in range(1, 11):

    if number % 2 == 0:
        continue

    print(number)


# 3. Pass

for number in range(5):

    if number == 2:
        pass

    print(number)


# 4. For-else: item found

skills = ["Python", "SQL", "Git"]

for skill in skills:

    if skill == "SQL":
        print("Found")
        break

else:
    print("Not found")


# 5. For-else: item not found

for skill in skills:

    if skill == "Java":
        print("Found")
        break

else:
    print("Not found")


# 6. While with break

count = 1

while count <= 10:

    if count == 5:
        break

    print(count)

    count += 1


# 7. While with continue

count = 0

while count < 10:

    count += 1

    if count % 2 == 0:
        continue

    print(count)


# 8. Skip invalid records

salaries = [25000, 0, -5000, 35000, 40000]

for salary in salaries:

    if salary <= 0:
        continue

    print("Valid salary:", salary)


# 9. Break inside nested loop

for row in range(3):

    for column in range(5):

        if column == 3:
            break

        print(row, column)


# 10. Pass as placeholder

def future_feature():
    pass


class Employee:
    pass
