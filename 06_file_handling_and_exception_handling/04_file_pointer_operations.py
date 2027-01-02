# =====================================
# 1. Creating sample file
# =====================================

with open("data/pointer.txt", "w", encoding="utf-8") as file:
    file.write("PYTHON")


# =====================================
# 2. tell() - Current position
# =====================================

with open("data/pointer.txt", "r", encoding="utf-8") as file:
    print(file.tell())   # 0

    print(file.read(3))  # PYT

    print(file.tell())   # 3


# =====================================
# 3. seek() - Change position
# =====================================

with open("data/pointer.txt", "r", encoding="utf-8") as file:
    print(file.read(3))

    file.seek(0)

    print(file.read())


# =====================================
# 4. Reading from specific position
# =====================================

with open("data/pointer.txt", "r", encoding="utf-8") as file:
    file.seek(3)

    print(file.read())

# HON


# =====================================
# 5. Read entire file twice
# =====================================

with open("data/pointer.txt", "r", encoding="utf-8") as file:
    print(file.read())

    file.seek(0)

    print(file.read())


# =====================================
# 6. seek in binary mode
# =====================================

with open("data/pointer.txt", "rb") as file:
    # Offset from beginning
    file.seek(2, 0)
    print(file.read(1))

    # Offset from current position
    file.seek(1, 1)
    print(file.read(1))

    # Offset from end
    file.seek(-2, 2)
    print(file.read())


# =====================================
# 7. truncate() - Reduce file size
# =====================================

with open("data/pointer.txt", "r+", encoding="utf-8") as file:
    file.seek(3)

    file.truncate()

with open("data/pointer.txt", "r", encoding="utf-8") as file:
    print(file.read())

# PYT


# =====================================
# 8. flush() - Flush buffered data
# =====================================

with open("data/log.txt", "a", encoding="utf-8") as file:
    file.write("Application started\n")

    file.flush()

    print("Data flushed")


# =====================================
# 9. Replacing file content
# =====================================

with open("data/replace.txt", "w", encoding="utf-8") as file:
    file.write("I like Java")

with open("data/replace.txt", "r", encoding="utf-8") as file:
    content = file.read()

content = content.replace("Java", "Python")

with open("data/replace.txt", "w", encoding="utf-8") as file:
    file.write(content)

print(content)
