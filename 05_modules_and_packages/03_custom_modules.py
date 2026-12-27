# =====================================
# 1. Import custom module
# =====================================

import calculator

print(calculator.add(10, 5))
print(calculator.subtract(10, 5))
print(calculator.multiply(10, 5))
print(calculator.divide(10, 5))


# =====================================
# 2. Access module variable
# =====================================

print(calculator.PI)


# =====================================
# 3. Import specific functions
# =====================================

from calculator import square, cube

print(square(5))
print(cube(3))


# =====================================
# 4. Import using alias
# =====================================

import calculator as calc

print(calc.add(100, 200))


# =====================================
# 5. Use function inside loop
# =====================================

numbers = [2, 3, 4, 5, 6]

for number in numbers:
    print(number, calc.square(number))


# =====================================
# 6. Filter using custom function
# =====================================

even_numbers = []

for number in numbers:
    if calc.is_even(number):
        even_numbers.append(number)

print(even_numbers)


# =====================================
# 7. Module information
# =====================================

print(calculator.__name__)
print(calculator.__file__)
