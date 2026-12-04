
from employee import Employee, Manager
from database import Database


def main():

    db = None

    try:
        db = Database()
        print("PostgreSQL connected successfully!")

        while True:

            print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
            print("1. Add Employee")
            print("2. View Employees")
            print("3. Search Employee")
            print("4. Update Employee")
            print("5. Delete Employee")
            print("6. Average Salary")
            print("7. Exit")

            choice = input("Enter choice: ")

            try:

                if choice == "1":

                    name = input("Enter name: ").strip()
                    department = input("Enter department: ").strip()
                    salary = float(input("Enter salary: "))

                    if not name or not department or salary <= 0:
                        raise ValueError("Invalid employee details")

                    emp_type = input(
                        "1. Employee  2. Manager: "
                    )

                    if emp_type == "1":
                        emp = Employee(name, department, salary)

                    elif emp_type == "2":
                        emp = Manager(name, department, salary)

                    else:
                        print("Invalid employee type")
                        continue

                    emp_id = db.add_employee(emp)
                    print("Employee added! ID:", emp_id)

                elif choice == "2":

                    employees = db.view_employees()

                    for emp in employees:
                        print(emp)

                    if not employees:
                        print("No employees found.")

                elif choice == "3":

                    emp_id = int(input("Enter employee ID: "))
                    emp = db.search_employee(emp_id)

                    print(emp if emp else "Employee not found")

                elif choice == "4":

                    emp_id = int(input("Enter employee ID: "))
                    name = input("Enter new name: ").strip()
                    department = input("Enter new department: ").strip()
                    salary = float(input("Enter new salary: "))

                    if not name or not department or salary <= 0:
                        raise ValueError("Invalid employee details")

                    updated = db.update_employee(
                        emp_id, name, department, salary
                    )

                    print(
                        "Employee updated!"
                        if updated else "Employee not found"
                    )

                elif choice == "5":

                    emp_id = int(input("Enter employee ID: "))
                    deleted = db.delete_employee(emp_id)

                    print(
                        "Employee deleted!"
                        if deleted else "Employee not found"
                    )

                elif choice == "6":

                    avg = db.average_salary()

                    print("Average salary:", avg if avg is not None else 0)

                elif choice == "7":

                    print("Thank you!")
                    break

                else:
                    print("Invalid choice!")

            except (ValueError, TypeError) as error:
                print("Input error:", error)

            except Exception as error:
                print("Operation failed:", error)

    except Exception as error:
        print("Database connection error:", error)

    finally:
        if db is not None:
            db.close()


if __name__ == "__main__":
    main()
