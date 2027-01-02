# =====================================
# 1. Creating and opening a file
# =====================================

file = open("data/sample.txt", "w", encoding="utf-8")

file.write("Welcome to Python File Handling")

file.close()


# =====================================
# 2. Reading a file
# =====================================

file = open("data/sample.txt", "r", encoding="utf-8")

content = file.read()

print(content)

file.close()


# =====================================
# 3. Using with statement
# =====================================

with open("data/sample.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)

# File closes automatically
print(file.closed)  # True


# =====================================
# 4. Checking file properties
# =====================================

with open("data/sample.txt", "r", encoding="utf-8") as file:
    print(file.name)
    print(file.mode)
    print(file.encoding)
    print(file.closed)

print(file.closed)


# =====================================
# 5. Checking file permissions
# =====================================

with open("data/sample.txt", "r", encoding="utf-8") as file:
    print(file.readable())
    print(file.writable())
    print(file.seekable())


# =====================================
# 6. Adding new content
# =====================================

with open("data/sample.txt", "a", encoding="utf-8") as file:
    file.write("\nLearning Python Developer skills")


# =====================================
# 7. Reading updated content
# =====================================

with open("data/sample.txt", "r", encoding="utf-8") as file:
    print(file.read())
