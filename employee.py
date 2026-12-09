from person import Person


class Employee(Person):

    def __init__(self, employee_id, name, age, department, salary):
        self.__employee_id = employee_id
        self.__name = name
        self.__age = age
        self.__department = department
        self.__salary = salary

    # Getter methods

    def get_employee_id(self):
        return self.__employee_id

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def get_department(self):
        return self.__department

    def get_salary(self):
        return self.__salary

    # Setter methods

    def set_name(self, name):
        self.__name = name

    def set_age(self, age):
        self.__age = age

    def set_department(self, department):
        self.__department = department

    def set_salary(self, salary):
        self.__salary = salary

    # Method overriding / Polymorphism

    def display(self):
        print("-" * 50)
        print("Employee ID :", self.__employee_id)
        print("Name        :", self.__name)
        print("Age         :", self.__age)
        print("Department  :", self.__department)
        print("Salary      :", self.__salary)
        print("-" * 50)

    # Convert object to dictionary

    def to_dict(self):
        return {
            "Employee ID": self.__employee_id,
            "Name": self.__name,
            "Age": self.__age,
            "Department": self.__department,
            "Salary": self.__salary
        }