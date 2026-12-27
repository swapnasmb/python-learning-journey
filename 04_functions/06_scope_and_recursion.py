"""
Scope, Closures and Recursion
"""


# 1. Local scope

def display_salary():

    salary = 35000

    print(salary)


display_salary()


# 2. Global scope

company = "ABC Technologies"

def display_company():

    print(company)


display_company()


# 3. Global keyword

counter = 0

def increment():

    global counter

    counter += 1


increment()
increment()

print(counter)


# 4. Enclosing scope

def outer():

    message = "Python"

    def inner():

        print(message)

    inner()


outer()


# 5. Nonlocal keyword

def counter_factory():

    count = 0

    def increment():

        nonlocal count

        count += 1

        return count

    return increment


counter = counter_factory()

print(counter())
print(counter())
print(counter())


# 6. Closure

def discount_factory(percentage):

    def calculate_discount(price):

        return price - price * percentage / 100

    return calculate_discount


discount_10 = discount_factory(10)

print(discount_10(1000))


# 7. Recursive factorial

def factorial(number):

    if number < 0:
        raise ValueError("Number must be non-negative")

    if number <= 1:
        return 1

    return number * factorial(number - 1)


print(factorial(5))


# 8. Recursive sum

def calculate_sum(number):

    if number < 0:
        raise ValueError("Number must be non-negative")

    if number == 0:
        return 0

    return number + calculate_sum(number - 1)


print(calculate_sum(10))


# 9. Recursive countdown

def countdown(number):

    if number <= 0:

        print("Finished")
        return

    print(number)

    countdown(number - 1)


countdown(5)
