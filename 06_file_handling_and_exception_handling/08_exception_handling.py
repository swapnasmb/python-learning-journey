try:
    # Risky code

except ExceptionType:
    # Handle error

else:
    # Executes when try succeeds

finally:
    # Executes whether try succeeds or fails

  # =====================================
# 1. Without exception handling
# =====================================

# print(10 / 0)

# ZeroDivisionError


# =====================================
# 2. Basic try-except
# =====================================

try:
    result = 10 / 0

except ZeroDivisionError:
    print("Cannot divide by zero")


# =====================================
# 3. Handling invalid input
# =====================================

try:
    number = int(input("Enter number: "))

    print(number * 2)

except ValueError:
    print("Please enter a valid number")


# =====================================
# 4. Handling multiple exceptions
# =====================================

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print(a / b)

except ValueError:
    print("Invalid input")

except ZeroDivisionError:
    print("Cannot divide by zero")


# =====================================
# 5. Handling multiple exceptions together
# =====================================

try:
    number = int("Python")

except (ValueError, TypeError) as error:
    print("Error:", error)


# =====================================
# 6. Getting exception message
# =====================================

try:
    result = 100 / 0

except ZeroDivisionError as error:
    print(error)
    print(type(error))


# =====================================
# 7. try-except-else
# =====================================

try:
    result = 100 / 5

except ZeroDivisionError:
    print("Division failed")

else:
    print("Division successful")
    print(result)


# =====================================
# 8. finally block
# =====================================

try:
    file = open(
        "data/students.txt",
        "r",
        encoding="utf-8"
    )

    print(file.read())

except FileNotFoundError:
    print("File not found")

else:
    print("File read successfully")

finally:
    print("Operation finished")


# =====================================
# 9. Exception handling inside loop
# =====================================

values = ["10", "20", "abc", "30", ""]

for value in values:
    try:
        print(int(value))

    except ValueError:
        print(f"Invalid value: {value}")

# Remaining records still execute.


# =====================================
# 10. Using pass
# =====================================

values = ["10", "abc", "20"]

for value in values:
    try:
        print(int(value))

    except ValueError:
        pass

# Avoid silently ignoring important errors
# in real production applications.


# =====================================
# 11. Using continue
# =====================================

for value in values:
    try:
        number = int(value)

    except ValueError:
        continue

    print(number * 2)


# =====================================
# 12. Nested exception handling
# =====================================

try:
    try:
        number = int("100")

        result = number / 0

    except ValueError:
        print("Invalid number")

except ZeroDivisionError:
    print("Division error")


# =====================================
# 13. Catching general exceptions
# =====================================

try:
    result = 10 / 0

except Exception as error:
    print("Something went wrong:", error)

# Prefer specific exception types
# whenever possible.


# =====================================
# 14. Finally with function return
# =====================================

def divide(a, b):
    try:
        return a / b

    except ZeroDivisionError:
        return None

    finally:
        print("Calculation finished")


print(divide(10, 2))
