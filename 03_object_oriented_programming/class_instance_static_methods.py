class Employee:
    company = "ABC Technologies"
    employee_count = 0
    
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.employee_count += 1

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")

    @classmethod
    def get_employee_count(cls):
        return cls.employee_count

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

    @staticmethod
    def is_valid_salary(salary):
        return salary > 0


emp1 = Employee("Alice", 50000)
emp2 = Employee("Bob", 60000)

emp1.display_details()
emp2.display_details()

print(Employee.get_employee_count())

Employee.change_company("XYZ Technologies")

print(emp1.company)
print(emp2.company)

print(Employee.is_valid_salary(emp1.salary))
print(Employee.is_valid_salary(emp2.salary))
