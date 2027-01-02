# =====================================
# 1. Raising ValueError
# =====================================

def check_age(age):
    if age < 18:
        raise ValueError("Age must be 18 or above")

    return "Eligible"


try:
    print(check_age(15))

except ValueError as error:
    print(error)


# =====================================
# 2. Raising TypeError
# =====================================

def add_numbers(a, b):
    if not isinstance(a, (int, float)):
        raise TypeError("First value must be numeric")

    if not isinstance(b, (int, float)):
        raise TypeError("Second value must be numeric")

    return a + b


try:
    print(add_numbers(10, "20"))

except TypeError as error:
    print(error)


# =====================================
# 3. Raising multiple exceptions
# =====================================

def withdraw(balance, amount):

    if not isinstance(amount, (int, float)):
        raise TypeError("Amount must be numeric")

    if amount <= 0:
        raise ValueError("Amount must be positive")

    if amount > balance:
        raise ValueError("Insufficient balance")

    return balance - amount


try:
    print(withdraw(1000, 1500))

except (TypeError, ValueError) as error:
    print(error)


# =====================================
# 4. Creating custom exception
# =====================================

class InvalidAgeError(Exception):
    pass


def validate_age(age):
    if age < 18:
        raise InvalidAgeError(
            "Age must be at least 18"
        )

    return "Registration successful"


try:
    print(validate_age(16))

except InvalidAgeError as error:
    print("Registration failed:", error)


# =====================================
# 5. Custom salary exception
# =====================================

class InvalidSalaryError(Exception):
    pass


def validate_salary(salary):
    if salary <= 0:
        raise InvalidSalaryError(
            "Salary must be greater than zero"
        )

    return salary


try:
    print(validate_salary(-5000))

except InvalidSalaryError as error:
    print(error)


# =====================================
# 6. Multiple custom exceptions
# =====================================

class BankingError(Exception):
    pass


class InsufficientBalanceError(BankingError):
    pass


class InvalidAmountError(BankingError):
    pass


def transfer(balance, amount):

    if amount <= 0:
        raise InvalidAmountError(
            "Amount must be positive"
        )

    if amount > balance:
        raise InsufficientBalanceError(
            "Insufficient balance"
        )

    return balance - amount


try:
    print(transfer(5000, 8000))

except InvalidAmountError as error:
    print(error)

except InsufficientBalanceError as error:
    print(error)


# =====================================
# 7. Exception chaining
# =====================================

def convert_salary(value):
    try:
        return float(value)

    except ValueError as error:
        raise ValueError(
            "Salary conversion failed"
        ) from error


try:
    convert_salary("abc")

except ValueError as error:
    print(error)
    print("Original error:", error.__cause__)


# =====================================
# 8. Re-raising an exception
# =====================================

def process_number(value):
    try:
        return int(value)

    except ValueError:
        print("Conversion failed")

        raise


try:
    process_number("Python")

except ValueError:
    print("Handled by caller")


# =====================================
# 9. Using assert for debugging
# =====================================

def calculate_total(price, quantity):
    assert price >= 0, "Price cannot be negative"
    assert quantity > 0, "Quantity must be positive"

    return price * quantity


try:
    print(calculate_total(100, -2))

except AssertionError as error:
    print(error)

# Assertions can be disabled with optimization.
# Do not use them for production input validation.
