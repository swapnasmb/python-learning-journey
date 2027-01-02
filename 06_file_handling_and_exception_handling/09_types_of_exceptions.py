# =====================================
# 1. ZeroDivisionError
# =====================================

try:
    print(10 / 0)

except ZeroDivisionError:
    print("Cannot divide by zero")


# =====================================
# 2. ValueError
# =====================================

try:
    print(int("Python"))

except ValueError:
    print("Invalid integer")


# =====================================
# 3. TypeError
# =====================================

try:
    print("10" + 20)

except TypeError:
    print("Incompatible data types")


# =====================================
# 4. IndexError
# =====================================

numbers = [10, 20, 30]

try:
    print(numbers[5])

except IndexError:
    print("Index out of range")


# =====================================
# 5. KeyError
# =====================================

employee = {"name": "Rahul"}

try:
    print(employee["salary"])

except KeyError:
    print("Key does not exist")


# Better alternative
print(employee.get("salary", 0))


# =====================================
# 6. NameError
# =====================================

try:
    print(undefined_variable)

except NameError:
    print("Variable is not defined")


# =====================================
# 7. AttributeError
# =====================================

try:
    number = 100

    number.append(200)

except AttributeError:
    print("Object has no such method")


# =====================================
# 8. FileNotFoundError
# =====================================

try:
    with open("data/missing.txt", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("File does not exist")


# =====================================
# 9. FileExistsError
# =====================================

try:
    with open("data/exclusive.txt", "x") as file:
        file.write("Hello")

    with open("data/exclusive.txt", "x") as file:
        file.write("Hello again")

except FileExistsError:
    print("File already exists")


# =====================================
# 10. ModuleNotFoundError
# =====================================

try:
    import unknown_python_module_example

except ModuleNotFoundError:
    print("Module is unavailable")


# =====================================
# 11. ImportError
# =====================================

try:
    from math import unknown_function_example

except ImportError:
    print("Cannot import requested name")


# =====================================
# 12. OverflowError
# =====================================

import math

try:
    print(math.exp(10000))

except OverflowError:
    print("Result is too large")


# =====================================
# 13. StopIteration
# =====================================

numbers = iter([10, 20])

try:
    print(next(numbers))
    print(next(numbers))
    print(next(numbers))

except StopIteration:
    print("Iterator is exhausted")


# =====================================
# 14. RecursionError
# =====================================

def recursive_function():
    return recursive_function()


try:
    recursive_function()

except RecursionError:
    print("Recursion limit exceeded")


# =====================================
# 15. UnicodeDecodeError
# =====================================

try:
    data = b"\xff"

    print(data.decode("utf-8"))

except UnicodeDecodeError:
    print("Invalid UTF-8 data")


# =====================================
# 16. PermissionError
# =====================================

def read_protected_file(path):
    try:
        with open(path, "r") as file:
            return file.read()

    except PermissionError:
        return "Permission denied"

# Actual result depends on OS permissions.


# =====================================
# 17. Checking exception hierarchy
# =====================================

print(ZeroDivisionError.__mro__)
print(FileNotFoundError.__mro__)
print(ModuleNotFoundError.__mro__)

print(issubclass(ZeroDivisionError, Exception))

BaseException
│
└── Exception
    ├── ArithmeticError
    │   ├── ZeroDivisionError
    │   └── OverflowError
    │
    ├── LookupError
    │   ├── IndexError
    │   └── KeyError
    │
    ├── OSError
    │   ├── FileNotFoundError
    │   ├── FileExistsError
    │   └── PermissionError
    │
    ├── ImportError
    │   └── ModuleNotFoundError
    │
    ├── ValueError
    ├── TypeError
    ├── NameError
    ├── AttributeError
    └── RuntimeError
        └── RecursionError
