# 02 — Functions and Arguments

## 1. Positional and Keyword Arguments

Python functions accept arguments through positional and keyword-based binding.

```python
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet("Alex")
greet("Sam", "Welcome")
greet(name="John", greeting="Good morning")
greet("David", greeting="Hi")
```

### Key observations

- Positional arguments are assigned based on their position.
- Keyword arguments are assigned using parameter names.
- Default values are used when an argument is not supplied.
- Positional arguments must precede keyword arguments in a function call.

## 2. Variable-Length Arguments: `*args` and `**kwargs`

Python supports functions that accept a variable number of arguments.

### `*args` — Positional Arguments

The `*` operator collects additional positional arguments into a tuple.

```python
def add_numbers(*args):
    total = 0

    for number in args:
        total += number

    return total

print(add_numbers(10, 20, 30))
```

Output:

```text
60
```

The name `args` is conventional, not a Python keyword.

### `**kwargs` — Keyword Arguments

The `**` operator collects additional keyword arguments into a dictionary.

```python
def display_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

display_details(name="Alex", age=25, role="Engineer")
```

### Using both together

```python
def process(a, b, *args, **kwargs):
    print("a:", a)
    print("b:", b)
    print("args:", args)
    print("kwargs:", kwargs)

process(10, 20, 30, 40, name="Alex", active=True)
```

Output:

```text
a: 10
b: 20
args: (30, 40)
kwargs: {'name': 'Alex', 'active': True}
```

### Argument unpacking

The same operators can unpack iterables and dictionaries during function calls.

```python
def calculate(a, b, c):
    return a + b + c

numbers = [10, 20, 30]
print(calculate(*numbers))

details = {"a": 10, "b": 20, "c": 30}
print(calculate(**details))
```

Both calls return `60`.

### Key observations

| Syntax | Behaviour |
|---|---|
| `*args` in definition | Collects positional arguments into a tuple |
| `**kwargs` in definition | Collects keyword arguments into a dictionary |
| `*iterable` in call | Unpacks iterable elements into positional arguments |
| `**dict` in call | Unpacks dictionary entries into keyword arguments |

## 3. Lambda Functions

A lambda function is a small anonymous function defined using the `lambda` keyword.

Syntax:

```python
lambda arguments: expression
```

### Regular function versus lambda

```python
def square(x):
    return x ** 2

square_lambda = lambda x: x ** 2

print(square(5))
print(square_lambda(5))
```

Both return `25`.

### Lambda with `map()`

`map()` applies a function to each element in an iterable.

```python
numbers = [1, 2, 3, 4, 5]

squared = list(map(lambda x: x ** 2, numbers))

print(squared)
```

Output:

```text
[1, 4, 9, 16, 25]
```

### Lambda with `filter()`

`filter()` retains elements for which the function returns `True`.

```python
numbers = [1, 2, 3, 4, 5, 6]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print(even_numbers)
```

Output:

```text
[2, 4, 6]
```

### Lambda with `sorted()`

A common use case is sorting a list of dictionaries using a common key.

```python
employees = [
    {"name": "John", "department": "Engineering", "salary": 50000},
    {"name": "Alice", "department": "HR", "salary": 70000},
    {"name": "Bob", "department": "Engineering", "salary": 60000},
    {"name": "David", "department": "HR", "salary": 55000}
]

result = sorted(employees, key=lambda emp: emp["salary"])

for employee in result:
    print(employee)
```

### Sorting by multiple keys

```python
result = sorted(
    employees,
    key=lambda emp: (emp["department"], emp["salary"])
)
```

The tuple specifies the sorting priority:

1. Department ascending.
2. Salary ascending within each department.

For department ascending and salary descending:

```python
result = sorted(
    employees,
    key=lambda emp: (emp["department"], -emp["salary"])
)
```

### `sorted()` versus `.sort()`

- `sorted(iterable)` returns a new sorted list.
- `list.sort()` modifies the original list in place and returns `None`.
- `reverse=True` reverses the complete sorting order, including all tuple keys.

## 4. Mutable Default Arguments

Default arguments are evaluated once when the function is defined, not each time it is called.

### Unsafe approach

```python
def add_item(item, items=[]):
    items.append(item)
    return items

print(add_item("A"))
print(add_item("B"))
print(add_item("C"))
```

Output:

```text
['A']
['A', 'B']
['A', 'B', 'C']
```

The same default list is reused across calls that omit `items`.

### Safe approach

```python
def add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items

print(add_item("A"))
print(add_item("B"))
print(add_item("C"))
```

Output:

```text
['A']
['B']
['C']
```

A new list is created for each call that omits the argument.

### Inspecting function defaults

Python exposes positional default values through `__defaults__`.

```python
def unsafe(items=[]):
    items.append(1)
    return items

print(unsafe.__defaults__)

unsafe()
print(unsafe.__defaults__)
```

The default tuple contains a reference to the same list, so its contents change when the function mutates that list.

### Key observations

- Mutable default objects persist between calls.
- Use `None` as a sentinel when a fresh mutable object is required per call.
- Passing an explicit list still passes the caller's original list by reference.
- `__defaults__` helps inspect positional default arguments.

## 5. Common Pitfalls

1. Confusing argument collection with argument unpacking.
2. Assuming `args` and `kwargs` are Python keywords.
3. Forgetting that `*args` produces a tuple, not a list.
4. Forgetting that `**kwargs` produces a dictionary.
5. Using lambda expressions for complex logic that would be clearer in a regular function.
6. Assuming `sorted()` modifies the original list.
7. Using mutable objects as default arguments without understanding their lifetime.
8. Assuming `zip()` checks that all iterables have equal lengths. By default, it stops at the shortest iterable.

## 6. Knowledge Checks

Predict the output before executing each example.

### Quiz 1 — Argument Binding

**Q1.**

```python
def process(a, b=10):
    print(a, b)

process(5)
process(5, 20)
process(b=30, a=10)
```

What is printed?

**Q2.**

```python
def process(a, b, *args, **kwargs):
    print(args)
    print(kwargs)

process(1, 2, 3, 4, x=5, y=6)
```

What are the types and values of `args` and `kwargs`?

**Q3.**

```python
def calculate(a, b, c):
    return a + b + c

values = [1, 2, 3]
print(calculate(*values))
```

What does the `*` operator do in this function call?

### Quiz 2 — Lambda and Sorting

**Q1.**

```python
values = [1, 2, 3, 4, 5]
result = list(map(lambda x: x * 2, values))
print(result)
```

Predict the output.

**Q2.**

```python
values = [1, 2, 3, 4, 5, 6]
result = list(filter(lambda x: x > 3, values))
print(result)
```

Predict the output.

**Q3.**

```python
data = [
    {"name": "A", "score": 80},
    {"name": "B", "score": 95},
    {"name": "C", "score": 80},
    {"name": "D", "score": 95}
]

result = sorted(data, key=lambda x: (-x["score"], x["name"]))
```

Explain the sorting priority.

**Q4.**

What is the difference between:

```python
result = sorted(data, key=lambda x: x["score"])
```

and:

```python
data.sort(key=lambda x: x["score"])
```

### Quiz 3 — Mutable Defaults

**Q1.**

```python
def collect(value, items=[]):
    items.append(value)
    return items

a = collect(1)
b = collect(2)

print(a)
print(b)
print(a is b)
```

Predict all three outputs.

**Q2.**

```python
def collect(value, items=None):
    if items is None:
        items = []

    items.append(value)
    return items

a = collect(1)
b = collect(2)

print(a)
print(b)
print(a is b)
```

What changes compared with Q1?

**Q3.**

```python
def collect(value, items=None):
    if items is None:
        items = []

    items.append(value)
    return items

existing = [10]
result = collect(20, existing)

print(existing)
print(result)
print(existing is result)
```

Does using `None` as a default prevent mutation of a list explicitly passed by the caller?

---

## 7. Practical Applications

Functions and arguments are fundamental to reusable Python code.

Common applications include:

- Flexible utility functions using `*args` and `**kwargs`.
- Data transformation using `map()` and `filter()`.
- Sorting structured records using `sorted()` and custom keys.
- Configurable functions using keyword and default arguments.
- Avoiding unintended shared state through safe default arguments.
- Building wrappers and decorators that forward arbitrary arguments.

## Learning objective

Develop a strong understanding of Python function argument binding, unpacking, flexible function signatures, lambda expressions and mutable default behaviour. Practise predicting execution and object behaviour before running code.
