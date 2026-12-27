def employee_details(name, salary):
    return f"Name: {name}, Salary: {salary}"


def annual_salary(salary):
    return salary * 12


print("Employee module loaded")

print("Module name:", __name__)


if __name__ == "__main__":

    print("Running employee module directly")

    print(employee_details("Rahul", 30000))

    print(annual_salary(30000))
