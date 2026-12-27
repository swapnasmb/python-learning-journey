"""
Conditional Statements in Python
"""


# 1. Simple if

salary = 40000

if salary > 30000:
    print("Eligible for salary review")


# 2. If-else

age = 25

if age >= 18:
    print("Eligible")

else:
    print("Not eligible")


# 3. If-elif-else

marks = 75

if marks >= 90:
    print("Grade A")

elif marks >= 75:
    print("Grade B")

elif marks >= 50:
    print("Grade C")

else:
    print("Fail")


# 4. Nested if

experience = 2
knows_python = True

if experience >= 1:

    if knows_python:
        print("Eligible for interview")

    else:
        print("Python skill required")

else:
    print("Insufficient experience")


# 5. Logical AND

salary = 35000
is_active = True

if salary >= 30000 and is_active:
    print("Eligible for bonus")


# 6. Logical OR

skills = ["Python", "SQL"]

if "Python" in skills or "Java" in skills:
    print("Programming skill available")


# 7. Logical NOT

is_blocked = False

if not is_blocked:
    print("Account accessible")


# 8. Membership operators

skills = ["Python", "SQL", "Git"]

if "Python" in skills:
    print("Python available")

if "Java" not in skills:
    print("Java unavailable")


# 9. Identity operators

value = None

if value is None:
    print("No value assigned")


# 10. Ternary operator

marks = 65

result = "Pass" if marks >= 40 else "Fail"

print(result)


# 11. Truthy and falsy values

data = []

if data:
    print("Data available")

else:
    print("Empty data")


# 12. Practical stock validation

product = "Laptop"
stock = 10
order_quantity = 3

if order_quantity <= 0:
    print("Invalid quantity")

elif order_quantity <= stock:
    print("Order accepted")

else:
    print("Insufficient stock")
