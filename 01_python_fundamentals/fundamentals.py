"""
Python Fundamentals
Concepts: Data Types, Type Conversion and Operators
"""

# 1. Variables and Data Types

product_name = "Laptop"
product_price = 45000.50
quantity = 2
in_stock = True

print("Product:", product_name)
print("Data type:", type(product_name))
print("Price type:", type(product_price))
print("Quantity type:", type(quantity))
print("Stock type:", type(in_stock))


# 2. Type Conversion

user_quantity = "5"
converted_quantity = int(user_quantity)

print("Converted quantity:", converted_quantity)


# 3. Arithmetic Operators

total_price = product_price * quantity

print("Total price:", total_price)
print("Price after discount:", total_price - 5000)


# 4. Comparison Operators

minimum_order = 50000

print("Eligible for offer:", total_price >= minimum_order)


# 5. Logical Operators

has_stock = True
payment_received = True

print("Process order:", has_stock and payment_received)
