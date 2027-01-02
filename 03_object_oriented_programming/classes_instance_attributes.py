# Class attributes vs instance attributes
class Employee:
    company = "ABC Technologies"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def __str__(self):
        return f"{self.company} {self.name} {self.salary}"

class Counter:
    count = 0

    def __init__(self, value=10):
        Counter.count += 1
        self.value = value

    def __str__(self):
        return f"Value:{self.value} Count:{self.count}"

emp1 = Employee("Alice", 50000)
emp2 = Employee("Bob", 60000)

emp1.company = "XYZ Tech"

print(emp1)
print(emp2)
print(Employee.company)

a = Counter(20)
b = Counter()

a.count = 100

print(a)
print(b)
print(Counter.count)
