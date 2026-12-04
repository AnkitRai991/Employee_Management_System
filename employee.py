
class Employee:

    def __init__(self, name, department, salary):
        self.name = name
        self.department = department
        self.__salary = salary

    # Encapsulation
    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary <= 0:
            raise ValueError("Salary must be positive")
        self.__salary = salary

    def calculate_bonus(self):
        return self.__salary * 0.10


# Inheritance
class Manager(Employee):

    # Polymorphism / Method Overriding
    def calculate_bonus(self):
        return self.get_salary() * 0.20
