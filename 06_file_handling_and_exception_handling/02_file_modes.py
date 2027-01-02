from pathlib import Path

Path("data").mkdir(exist_ok=True)


# =====================================
# 1. Write mode - w
# =====================================

with open("data/modes.txt", "w", encoding="utf-8") as file:
    file.write("Python\n")
    file.write("SQL\n")
    file.write("Django\n")

# Warning: Running this block again
# replaces the existing content.


# =====================================
# 2. Read mode - r
# =====================================

with open("data/modes.txt", "r", encoding="utf-8") as file:
    print(file.read())


# =====================================
# 3. Append mode - a
# =====================================

with open("data/modes.txt", "a", encoding="utf-8") as file:
    file.write("Flask\n")
    file.write("FastAPI\n")


# =====================================
# 4. Exclusive creation mode - x
# =====================================

try:
    with open("data/new_file.txt", "x", encoding="utf-8") as file:
        file.write("New file created")

except FileExistsError:
    print("File already exists")


# =====================================
# 5. Read and write mode - r+
# =====================================

with open("data/modes.txt", "r+", encoding="utf-8") as file:
    print(file.read())

    file.write("Git\n")


# =====================================
# 6. Write and read mode - w+
# =====================================

with open("data/write_read.txt", "w+", encoding="utf-8") as file:
    file.write("Python Developer")

    file.seek(0)

    print(file.read())


# =====================================
# 7. Append and read mode - a+
# =====================================

with open("data/modes.txt", "a+", encoding="utf-8") as file:
    file.write("Docker\n")

    # Append mode starts at the end
    file.seek(0)

    print(file.read())


# =====================================
# 8. Binary write mode - wb
# =====================================

with open("data/binary_file.bin", "wb") as file:
    file.write(b"Hello Python")


# =====================================
# 9. Binary read mode - rb
# =====================================

with open("data/binary_file.bin", "rb") as file:
    content = file.read()

    print(content)
    print(type(content))


# =====================================
# 10. Binary append mode - ab
# =====================================

with open("data/binary_file.bin", "ab") as file:
    file.write(b" Developer")


# Text mode
with open("data/example.txt", "w", encoding="utf-8") as file:
    file.write("Python")

# Binary mode
with open("data/example.bin", "wb") as file:
    file.write(b"Python")
