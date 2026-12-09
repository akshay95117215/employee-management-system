from employee import Employee


class EmployeeManager:

    def __init__(self):
        self.employees = []

    # Add employee
    def add_employee(self, employee):

        employee_id = employee.get_employee_id().strip()

        if not employee_id:
            print("Employee ID cannot be empty.")
            return

        if self.search_employee_return(employee_id):
            print("Duplicate Employee ID! Employee already exists.")
            return

        self.employees.append(employee)

        print("Employee Added Successfully!")

    # View all employees
    def view_employees(self):

        if not self.employees:
            print("No employee records found.")
            return

        print("\n========== EMPLOYEE RECORDS ==========")

        for employee in self.employees:
            employee.display()

    # Search employee and return object
    def search_employee_return(self, employee_id):

        employee_id = employee_id.strip()

        for employee in self.employees:

            if employee.get_employee_id().strip() == employee_id:
                return employee

        return None

    # Search employee
    def search_employee(self, employee_id):

        employee = self.search_employee_return(employee_id)

        if employee:

            print("\nEmployee Found!")

            employee.display()

        else:

            print("Employee Not Found!")

    # Update employee
    def update_employee(self, employee_id):

        employee = self.search_employee_return(employee_id)

        if not employee:

            print("Employee Not Found!")
            return

        print("\nEnter Updated Details")

        name = input("Enter New Name: ").strip()

        age = int(input("Enter New Age: "))

        department = input(
            "Enter New Department: "
        ).strip()

        salary = float(
            input("Enter New Salary: ")
        )

        if not name or not department:

            print("Name and department cannot be empty.")
            return

        if age <= 0 or age > 100:

            print("Age must be between 1 and 100.")
            return

        if salary < 0:

            print("Salary cannot be negative.")
            return

        employee.name = name
        employee.age = age
        employee.department = department
        employee.salary = salary

        print("Employee Updated Successfully!")

    # Delete employee
    def delete_employee(self, employee_id):

        employee = self.search_employee_return(employee_id)

        if not employee:

            print("Employee Not Found!")
            return

        self.employees.remove(employee)

        print("Employee Deleted Successfully!")