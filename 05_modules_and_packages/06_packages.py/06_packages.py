# =====================================
# 1. Import package modules
# =====================================

from utilities import calculator
from utilities import string_tools
from utilities import validation

print(calculator.add(10, 20))

print(string_tools.clean_text("  PYTHON  "))

print(validation.is_valid_email("test@gmail.com"))


# =====================================
# 2. Import specific functions
# =====================================

from utilities.calculator import multiply, divide

print(multiply(5, 4))

print(divide(20, 5))


# =====================================
# 3. Import directly from package
# =====================================

from utilities import add, clean_text, is_valid_email

print(add(100, 200))

print(clean_text("  HELLO WORLD  "))

print(is_valid_email("hello@gmail.com"))


# =====================================
# 4. String operations
# =====================================

text = "  Python Developer  "

print(string_tools.clean_text(text))

print(string_tools.reverse_text(text))

print(string_tools.count_words(text))

print(string_tools.capitalize_text(text))

print(string_tools.remove_spaces(text))


# =====================================
# 5. Validation operations
# =====================================

print(validation.is_valid_age(25))

print(validation.is_valid_age(15))

print(validation.is_valid_password("Python123"))

print(validation.is_valid_password("python"))
