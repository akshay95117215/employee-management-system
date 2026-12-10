from employee import Employee
from employee_manager import EmployeeManager


manager = EmployeeManager()


def main():

    while True:

        print("\n========== EMPLOYEE MANAGEMENT SYSTEM ==========")

        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Exit")

        choice = input(
            "\nEnter Your Choice: "
        ).strip()

        try:

            if choice == "1":

                employee_id = input(
                    "Enter Employee ID: "
                ).strip()

                name = input(
                    "Enter Name: "
                ).strip()

                age = int(
                    input("Enter Age: ")
                )

                department = input(
                    "Enter Department: "
                ).strip()

                salary = float(
                    input("Enter Salary: ")
                )

                if not employee_id or not name or not department:

                    print(
                        "All text fields are required."
                    )

                    continue

                if age <= 0 or age > 100:

                    print(
                        "Age must be between 1 and 100."
                    )

                    continue

                if salary < 0:

                    print(
                        "Salary cannot be negative."
                    )

                    continue

                employee = Employee(
                    employee_id,
                    name,
                    age,
                    department,
                    salary
                )

                manager.add_employee(employee)

            elif choice == "2":

                manager.view_employees()

            elif choice == "3":

                employee_id = input(
                    "Enter Employee ID: "
                ).strip()

                manager.search_employee(employee_id)

            elif choice == "4":

                employee_id = input(
                    "Enter Employee ID to Update: "
                ).strip()

                manager.update_employee(employee_id)

            elif choice == "5":

                employee_id = input(
                    "Enter Employee ID to Delete: "
                ).strip()

                manager.delete_employee(employee_id)

            elif choice == "6":

                print(
                    "Thank You! Application Closed."
                )

                break

            else:

                print(
                    "Invalid Choice! Please select 1 to 6."
                )

        except ValueError:

            print(
                "Invalid Numeric Input! "
                "Please enter valid numbers."
            )

        except OSError as error:

            print("File Error:", error)


if __name__ == "__main__":

    main()
   