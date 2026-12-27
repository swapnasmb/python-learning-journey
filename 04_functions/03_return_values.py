"""
Return Values in Python
"""


# 1. Single return value

def square(number):
    return number ** 2


print(square(5))


# 2. Multiple return values

def salary_details(basic, bonus):

    total = basic + bonus

    return basic, bonus, total


basic, bonus, total = salary_details(30000, 5000)

print(basic, bonus, total)


# 3. Return dictionary

def employee_profile(name, salary):

    return {
        "name": name,
        "salary": salary
    }


print(employee_profile("Rahul", 35000))


# 4. Return list

def eligible_salaries(salaries):

    result = []

    for salary in salaries:

        if salary >= 30000:
            result.append(salary)

    return result


print(eligible_salaries([20000, 35000, 45000]))


# 5. Conditional return

def check_eligibility(age):

    if age >= 18:
        return "Eligible"

    return "Not eligible"


print(check_eligibility(25))


# 6. Early return

def calculate_average(numbers):

    if not numbers:
        return None

    return sum(numbers) / len(numbers)


print(calculate_average([10, 20, 30]))
print(calculate_average([]))


# 7. Return vs print

def calculate_total(price, quantity):
    return price * quantity


total = calculate_total(500, 3)

print(total)
print(total + 100)


# 8. Returning another function

def multiplier(factor):

    def multiply(number):
        return number * factor

    return multiply


double = multiplier(2)
triple = multiplier(3)

print(double(10))
print(triple(10))
