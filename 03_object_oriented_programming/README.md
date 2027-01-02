# 03 — Object-Oriented Programming

## 1. Classes and Objects

Object-oriented programming (OOP) is a programming paradigm that organises code around objects, which combine data (attributes) and behaviour (methods).

A **class** is a blueprint for creating objects. An **object** is an instance of a class.

```python
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_details(self):
        print(f"{self.brand} {self.model} {self.year}")


car1 = Car("Toyota", "Etios", 2018)
car2 = Car("Honda", "City", 2015)

car1.display_details()
car2.display_details()

print(type(car1))
print(isinstance(car1, Car))
```

### Key observations

- `class` defines a class.
- `__init__()` initialises an object when it is created.
- `self` refers to the current instance.
- Attributes store object data.
- Methods define object behaviour.
- Multiple objects can be created from the same class, each maintaining its own instance attributes.
- `type()` identifies an object's type.
- `isinstance()` checks whether an object is an instance of a class or its subclass.

## 2. Class Attributes vs Instance Attributes

Python classes support two common types of attributes.

### Instance attributes

Instance attributes belong to individual objects. Each instance maintains its own values.

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


emp1 = Employee("Alice", 50000)
emp2 = Employee("Bob", 60000)

print(emp1.name, emp1.salary)
print(emp2.name, emp2.salary)
```

### Class attributes

Class attributes belong to the class and are shared by instances unless an instance creates an attribute with the same name.

```python
class Employee:
    company = "ABC Technologies"

    def __init__(self, name):
        self.name = name


emp1 = Employee("Alice")
emp2 = Employee("Bob")

print(emp1.company)
print(emp2.company)
print(Employee.company)
```

All three expressions return `"ABC Technologies"`.

### Attribute lookup and instance assignment

```python
emp1.company = "XYZ Technologies"

print(emp1.company)
print(emp2.company)
print(Employee.company)
```

Output:

```text
XYZ Technologies
ABC Technologies
ABC Technologies
```

Assigning `emp1.company` creates an instance attribute that shadows the class attribute. It does not modify the original class attribute.

### Attribute lookup

For ordinary instance attribute lookup, Python checks:

1. Instance attributes.
2. Class attributes.
3. Parent classes according to the Method Resolution Order (MRO).

### Key observations

- Instance attributes are generally defined using `self`.
- Class attributes are defined directly inside the class.
- Class attributes can be accessed using the class or an instance.
- Assigning an attribute through an instance does not automatically modify the class attribute.
- Mutable class attributes require care because instances may share the same mutable object.

## 3. Instance, Class and Static Methods

Python supports three common method types.

### Instance methods

Instance methods operate on a particular object and receive `self` automatically.

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")


emp1 = Employee("Alice", 50000)
emp1.display_details()
```

Calling `emp1.display_details()` is equivalent to:

```python
Employee.display_details(emp1)
```

### Class methods

Class methods operate on the class and receive `cls` automatically.

They are defined using `@classmethod`.

```python
class Employee:
    employee_count = 0

    def __init__(self, name):
        self.name = name
        Employee.employee_count += 1

    @classmethod
    def get_employee_count(cls):
        return cls.employee_count


emp1 = Employee("Alice")
emp2 = Employee("Bob")

print(Employee.get_employee_count())
```

Output:

```text
2
```

Class methods can also be used to modify class-level attributes and implement alternative constructors.

### Static methods

Static methods do not receive `self` or `cls` automatically.

They are defined using `@staticmethod`.

```python
class Employee:

    @staticmethod
    def is_valid_salary(salary):
        return salary > 0


print(Employee.is_valid_salary(50000))
print(Employee.is_valid_salary(-100))
```

Output:

```text
True
False
```

Static methods are useful for utility operations logically associated with a class but not dependent on instance or class state.

### Comparison

| Feature | Instance method | Class method | Static method |
|---|---|---|---|
| Decorator | None | `@classmethod` | `@staticmethod` |
| First parameter | `self` | `cls` | None automatically |
| Instance state | Yes | Not automatically | Not automatically |
| Class state | Yes | Yes | Not automatically |
| Typical use | Object behaviour | Class-level operations | Utility logic |

## 4. Inheritance and `super()`

Inheritance allows a child class to reuse and extend functionality defined in a parent class.

```python
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def start(self):
        print("Vehicle started")


class ElectricCar(Vehicle):
    def __init__(self, brand, model, battery_capacity):
        super().__init__(brand, model)
        self.battery_capacity = battery_capacity

    def display(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Battery: {self.battery_capacity} kWh")


car = ElectricCar("Tesla", "Model 3", 60)

car.start()
car.display()
```

### Key observations

- `ElectricCar(Vehicle)` establishes inheritance.
- `ElectricCar` inherits the methods and attributes provided by `Vehicle`.
- `super()` delegates to the next implementation in the Method Resolution Order.
- `super().__init__()` invokes the parent constructor in this simple inheritance example.
- The child class can introduce additional attributes and methods.

### Method overriding

A child class can redefine a method inherited from its parent.

```python
class Vehicle:
    def start(self):
        print("Vehicle started")


class ElectricCar(Vehicle):
    def start(self):
        print("Electric vehicle powered on")


car = ElectricCar()
car.start()
```

Output:

```text
Electric vehicle powered on
```

The child implementation overrides the parent's implementation.

### Extending parent behaviour using `super()`

```python
class Vehicle:
    def start(self):
        print("Vehicle started")


class ElectricCar(Vehicle):
    def start(self):
        super().start()
        print("Battery system activated")


car = ElectricCar()
car.start()
```

Output:

```text
Vehicle started
Battery system activated
```

`super()` allows a child implementation to extend existing behaviour instead of completely replacing it.

### Method Resolution Order (MRO)

Python uses MRO to determine the order in which classes are searched for methods and attributes.

```python
class A:
    def show(self):
        print("Class A")


class B(A):
    def show(self):
        print("Class B")


class C(B):
    pass


obj = C()
obj.show()

print(C.mro())
```

The MRO is:

```text
C → B → A → object
```

Since `C` doesn't implement `show()`, Python finds it in `B`.

### Key observations

- Inheritance supports code reuse and extension.
- Method overriding provides specialised behaviour in subclasses.
- `super()` follows MRO rather than simply referring to a fixed parent class.
- MRO becomes particularly important when multiple inheritance is involved.

## 5. Encapsulation

Encapsulation combines data and the methods that operate on it within a class, while providing controlled access to the object's internal state.

Python uses naming conventions, name mangling and properties to support encapsulation.

### Public attributes

Public attributes can be accessed and modified directly.

```python
class BankAccount:
    def __init__(self, balance):
        self.balance = balance


account = BankAccount(10000)

print(account.balance)
account.balance = 15000
```

### Protected attributes — single underscore

A single leading underscore indicates that an attribute is intended for internal use.

```python
class BankAccount:
    def __init__(self, balance):
        self._balance = balance


account = BankAccount(10000)

print(account._balance)
account._balance = 15000
```

Python does not enforce access restrictions on single-underscore attributes. It is a convention indicating that the attribute is an internal implementation detail.

### Private attributes — double underscore

A double leading underscore triggers name mangling.

```python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance


account = BankAccount(10000)

# print(account.__balance)  # AttributeError

print(account._BankAccount__balance)
```

Python transforms `__balance` into `_BankAccount__balance`.

Name mangling helps prevent accidental access and naming collisions. It is not strict privacy or a security mechanism.

### Controlled access through methods

```python
class BankAccount:
    def __init__(self, balance):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")

        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.__balance:
            raise ValueError("Insufficient balance")

        self.__balance -= amount

    def get_balance(self):
        return self.__balance


account = BankAccount(10000)
account.deposit(2000)
account.withdraw(3000)

print(account.get_balance())
```

Output:

```text
9000
```

Validation is performed within the class before the internal state is modified.

### Properties

Python provides `@property` to expose methods using attribute-like syntax.

```python
class Product:
    def __init__(self, price):
        self._price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Price must be positive")

        self._price = value


product = Product(100)

print(product.price)

product.price = 200

print(product.price)
```

### Understanding property decorators

- `@property` defines the getter and creates a property named after the getter method.
- `@price.setter` attaches setter behaviour to the existing `price` property.
- `self._price` is the internal storage attribute.
- The property name and internal storage attribute do not have to be identical.
- The setter is invoked when assigning through `product.price = value`.
- Direct assignment to `product._price` bypasses the property setter.

A property can also be read-only by defining a getter without a setter.

### Attribute naming comparison

| Naming | Meaning | Direct access |
|---|---|---|
| `price` | Public attribute | Allowed |
| `_price` | Internal-use convention | Allowed |
| `__price` | Name-mangled attribute | Possible through mangled name |
| `price` property | Public controlled interface | Getter/setter behaviour |

### Key observations

- Encapsulation helps protect object invariants.
- Python does not enforce conventional private access.
- Properties allow validation without requiring explicit getter and setter method calls.
- A single underscore is commonly sufficient for internal implementation attributes.
- Double underscore is useful when name mangling is specifically needed.

## 6. Polymorphism

Polymorphism means many forms. The same interface or operation can produce different behaviour depending on the object.

### Method overriding

```python
class Animal:
    def speak(self):
        print("Animal makes a sound")


class Dog(Animal):
    def speak(self):
        print("Dog barks")


class Cat(Animal):
    def speak(self):
        print("Cat meows")


animals = [Dog(), Cat(), Animal()]

for animal in animals:
    animal.speak()
```

Output:

```text
Dog barks
Cat meows
Animal makes a sound
```

The same method call produces different results depending on the actual object.

### Duck typing

Python often focuses on the behaviour an object provides rather than requiring a specific inheritance relationship.

```python
class Dog:
    def speak(self):
        print("Woof!")


class Robot:
    def speak(self):
        print("Electronic voice activated")


class Human:
    def speak(self):
        print("Hello!")


def make_it_speak(obj):
    obj.speak()


make_it_speak(Dog())
make_it_speak(Robot())
make_it_speak(Human())
```

All three classes implement `speak()`, so the same function can operate on all three objects.

They do not need to inherit from a common application-specific parent class.

### Built-in polymorphism

Python's built-in functions and operators can work with different object types.

```python
print(len("Python"))
print(len([10, 20, 30]))
print(len({"name": "Alex", "age": 25}))
```

Similarly, the `+` operator behaves differently depending on the operands.

```python
print(10 + 20)
print("Hello " + "World")
print([1, 2] + [3, 4])
```

### Operator overloading

Python allows classes to define operator behaviour through special methods, also called dunder methods.

```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


v1 = Vector(2, 3)
v2 = Vector(4, 5)

result = v1 + v2

print(result)
```

Output:

```text
Vector(6, 8)
```

The expression `v1 + v2` invokes the `__add__()` implementation.

### Common special methods

| Operation | Special method |
|---|---|
| `+` | `__add__()` |
| `-` | `__sub__()` |
| `*` | `__mul__()` |
| `==` | `__eq__()` |
| `<` | `__lt__()` |
| `len()` | `__len__()` |
| `str()` | `__str__()` |
| `repr()` | `__repr__()` |

### Key observations

- Polymorphism allows different objects to respond to the same operation.
- Method overriding is one way to achieve polymorphism.
- Duck typing supports polymorphism without requiring common inheritance.
- Operator overloading customises how operators work with user-defined objects.

## 7. Abstraction and Abstract Base Classes

Abstraction exposes essential functionality while hiding implementation details.

An abstract interface defines what a class should provide without requiring the user of that class to know its internal implementation.

Python provides the `abc` module to implement abstract base classes.

### Abstract Base Classes (ABC)

```python
from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass
```

- `ABC` is used as the base class for an abstract class.
- `@abstractmethod` marks a method that concrete subclasses must implement.
- An abstract class cannot be instantiated while it has unimplemented abstract methods.

### Implementing an abstract class

```python
from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class CreditCardPayment(Payment):

    def pay(self, amount):
        print(f"Paid using Credit Card: {amount}")


class UPIPayment(Payment):

    def pay(self, amount):
        print(f"Paid using UPI: {amount}")


payment1 = CreditCardPayment()
payment2 = UPIPayment()

payment1.pay(1000)
payment2.pay(500)
```

Both concrete classes implement the required interface with their own behaviour.

### What happens when an abstract method is not implemented?

```python
class CashPayment(Payment):
    pass


payment = CashPayment()
```

Python raises `TypeError` when attempting to instantiate `CashPayment`.

An important distinction is that Python permits the subclass definition. The error occurs when an attempt is made to instantiate a class that still has unimplemented abstract methods.

### Abstract classes can contain concrete methods

```python
from abc import ABC, abstractmethod


class Payment(ABC):

    def validate_amount(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

    @abstractmethod
    def pay(self, amount):
        pass


class UPIPayment(Payment):

    def pay(self, amount):
        self.validate_amount(amount)
        print(f"UPI payment successful: {amount}")


payment = UPIPayment()
payment.pay(1000)
```

Here:

- `validate_amount()` is a concrete method shared by subclasses.
- `pay()` is an abstract method that subclasses must implement.

### Inspecting abstract methods

```python
print(Payment.__abstractmethods__)
print(UPIPayment.__abstractmethods__)
```

The abstract method set indicates which abstract methods remain unimplemented.

### ABC versus ordinary inheritance

| Feature | Ordinary parent class | Abstract Base Class |
|---|---|---|
| Instantiation | Usually allowed | Not while abstract methods remain |
| Abstract methods | Not required | Can define them |
| Enforces implementation contract | No | Yes |
| Shared implementation | Yes | Yes |
| Main purpose | Reuse and extension | Define an interface and enforce implementation |

### Key observations

- ABCs define interfaces and implementation contracts.
- Concrete subclasses must implement all inherited abstract methods.
- Abstract classes can contain both abstract and concrete methods.
- Abstract-method enforcement happens at instantiation.
- ABCs do not guarantee that the implementation is logically correct; they enforce the presence of required implementations.

## 8. Comparison of the Four OOP Principles

| Principle | Core idea | Python mechanisms |
|---|---|---|
| Encapsulation | Bundle data and behaviour and control access | Properties, naming conventions |
| Abstraction | Expose essential interfaces and hide implementation details | ABC, `@abstractmethod` |
| Inheritance | Reuse and extend existing classes | Parent-child classes, `super()` |
| Polymorphism | Common operation with different implementations | Overriding, duck typing, operator overloading |

## 9. Knowledge Checks

Predict the output before executing each example.

### Quiz 1 — Classes and Attributes

**Q1.**

```python
class Counter:
    count = 0

    def __init__(self):
        Counter.count += 1
        self.value = 10


a = Counter()
b = Counter()

a.value = 20
a.count = 100

print(a.value)
print(b.value)
print(a.count)
print(b.count)
print(Counter.count)
```

Predict all five outputs. Explain the difference between `a.count` and `Counter.count`.

**Q2.**

```python
class Demo:
    value = 10

    def instance_method(self):
        return self.value

    @classmethod
    def class_method(cls):
        return cls.value

    @staticmethod
    def static_method(number):
        return number * 2


obj = Demo()
obj.value = 20

print(obj.instance_method())
print(Demo.class_method())
print(obj.static_method(5))
```

Predict the output and explain what each method receives.

### Quiz 2 — Inheritance and MRO

**Q1.**

```python
class A:
    def display(self):
        print("A")


class B(A):
    def display(self):
        super().display()
        print("B")


class C(B):
    pass


obj = C()
obj.display()
```

Predict the output and explain the MRO.

**Q2.**

```python
class A:
    value = 10


class B(A):
    value = 20


class C(B):
    pass


obj = C()

print(obj.value)

obj.value = 30

print(obj.value)
print(A.value, B.value, C.value)
```

Explain why assigning `obj.value` does not modify the class attributes.

### Quiz 3 — Encapsulation and Properties

**Q1.**

```python
class Product:
    def __init__(self, price):
        self.__price = price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Price must be positive")

        self.__price = value


p = Product(100)

p.price = 200
print(p.price)

p.__price = 500
print(p.price)
```

Predict the output and explain why the second assignment does not invoke the property setter.

**Q2.**

```python
class Account:
    def __init__(self, balance):
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError("Invalid balance")

        self._balance = amount


account = Account(1000)

account.balance = 2000
account._balance = -500

print(account.balance)
```

Predict the output and explain the difference between accessing the property and directly accessing the internal attribute.

### Quiz 4 — Polymorphism and Abstraction

**Q1.**

```python
class A:
    def process(self):
        return "A"


class B(A):
    def process(self):
        return super().process() + "B"


class C:
    def process(self):
        return "C"


def execute(obj):
    return obj.process()


objects = [A(), B(), C()]

for obj in objects:
    print(execute(obj))
```

Predict the output. Does C need to inherit from A?

**Q2.**

```python
from abc import ABC, abstractmethod


class Device(ABC):

    @abstractmethod
    def start(self):
        pass

    def status(self):
        return "Device ready"


class Laptop(Device):

    def start(self):
        return "Laptop started"


class Mobile(Device):
    pass


devices = [Laptop(), Mobile()]

for device in devices:
    print(device.status())
    print(device.start())
```

At what point does the code fail? Does any output get printed before the exception?

## Learning Objective

Develop a strong understanding of Python's object-oriented programming model, including classes, objects, attributes, methods, inheritance, encapsulation, polymorphism and abstraction.

Practise tracing attribute lookup, object state, method resolution and abstract-method enforcement before executing code.

The objective is to understand not just OOP syntax, but how Python implements object behaviour and how these principles support maintainable, reusable and extensible software.
