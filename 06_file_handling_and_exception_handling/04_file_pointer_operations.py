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

import os
import shutil
from pathlib import Path

base = Path("data")

base.mkdir(exist_ok=True)


# =====================================
# 1. Create a file
# =====================================

file_path = base / "report.txt"

file_path.touch()

print(file_path)


# =====================================
# 2. Check file exists
# =====================================

print(file_path.exists())

# Using os module
print(os.path.exists(file_path))


# =====================================
# 3. Check file or directory
# =====================================

print(file_path.is_file())
print(base.is_dir())


# =====================================
# 4. Write content
# =====================================

file_path.write_text(
    "Python Developer Roadmap",
    encoding="utf-8"
)


# =====================================
# 5. Read content
# =====================================

print(file_path.read_text(encoding="utf-8"))


# =====================================
# 6. Get file information
# =====================================

print(file_path.name)
print(file_path.stem)
print(file_path.suffix)
print(file_path.absolute())
print(file_path.stat().st_size)


# =====================================
# 7. Copy a file
# =====================================

backup_path = base / "report_backup.txt"

shutil.copy2(file_path, backup_path)


# =====================================
# 8. Rename a file
# =====================================

renamed_path = base / "monthly_report.txt"

if file_path.exists() and not renamed_path.exists():
    file_path.rename(renamed_path)


# =====================================
# 9. Create directories
# =====================================

reports = base / "reports"

reports.mkdir(exist_ok=True)


# Nested folders
archive = base / "archive" / "2026" / "December"

archive.mkdir(parents=True, exist_ok=True)


# =====================================
# 10. Move a file
# =====================================

destination = reports / "monthly_report.txt"

if renamed_path.exists() and not destination.exists():
    shutil.move(str(renamed_path), str(destination))


# =====================================
# 11. List all files and folders
# =====================================

for item in base.iterdir():
    print(item.name)


# =====================================
# 12. List only text files
# =====================================

for item in base.glob("*.txt"):
    print(item)


# =====================================
# 13. Search recursively
# =====================================

for item in base.rglob("*.txt"):
    print(item)


# =====================================
# 14. Get file size
# =====================================

if destination.exists():
    size_bytes = destination.stat().st_size

    print("Bytes:", size_bytes)
    print("KB:", round(size_bytes / 1024, 2))


# =====================================
# 15. Working with extensions
# =====================================

sample = Path("employee.csv")

print(sample.suffix)       # .csv
print(sample.stem)         # employee
print(sample.name)         # employee.csv


# =====================================
# 16. Change extension in path
# =====================================

new_path = sample.with_suffix(".json")

print(new_path)

# This changes the path object,
# not the actual file format.


# =====================================
# 17. Delete a file
# =====================================

if backup_path.exists():
    backup_path.unlink()


# =====================================
# 18. Delete an empty directory
# =====================================

empty_folder = base / "temporary"

empty_folder.mkdir(exist_ok=True)

empty_folder.rmdir()


# =====================================
# 19. Copy an entire directory
# =====================================

backup_folder = base / "reports_backup"

shutil.copytree(
    reports,
    backup_folder,
    dirs_exist_ok=True
)


# =====================================
# 20. Delete a non-empty directory
# =====================================

if backup_folder.exists():
    shutil.rmtree(backup_folder)

# Be careful: rmtree deletes the
# directory and its contents.
