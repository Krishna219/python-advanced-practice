# Iterables, Iterators and Generators

## 1. Introduction

Python uses the iterator protocol to support iteration over collections and other sequences of data.

Understanding iterables, iterators and generators is important for writing memory-efficient and reusable Python programs.

This lesson covers:

- Iterables and iterators
- `iter()` and `next()`
- Iterator protocol
- Custom iterator implementation
- Generators and `yield`
- Generator expressions and lazy evaluation
- `yield from`
- `send()` and bidirectional communication
- Generator termination using `close()`
- Practical applications and common pitfalls

---

## 2. Iterables vs Iterators

### Iterable

An iterable is an object capable of returning an iterator.

Common examples include:

- Lists
- Tuples
- Strings
- Dictionaries
- Sets
- Files

An iterable supports the `iter()` operation.

```python
numbers = [10, 20, 30]

iterator = iter(numbers)

print(iterator)
```

`iter(numbers)` returns an iterator object, not the first element of the list.

### Iterator

An iterator is an object that produces elements one at a time and maintains its current iteration state.

An iterator supports:

- `iter()` — returns the iterator itself.
- `next()` — retrieves the next element.

```python
numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator))  # 10
print(next(iterator))  # 20
print(next(iterator))  # 30
```

Calling `next()` after the iterator is exhausted raises `StopIteration`.

### Important distinction

| Property | Iterable | Iterator |
|---|---|---|
| Provides an iterator | Yes | Is an iterator |
| Supports `iter()` | Yes | Yes |
| Supports `next()` | Not necessarily | Yes |
| Maintains iteration state | Not necessarily | Yes |
| Can provide fresh iterators | Generally yes | Returns itself |

An iterator is also an iterable, but not every iterable is an iterator.

Calling `iter()` multiple times on a list creates independent iterator objects.

```python
numbers = [10, 20, 30]

iterator1 = iter(numbers)
iterator2 = iter(numbers)

print(iterator1 is iterator2)  # False

print(next(iterator1))  # 10
print(next(iterator1))  # 20

print(next(iterator2))  # 10
```

Each iterator maintains its own independent state.

---

## 3. How a for Loop Works Internally

Python's `for` loop uses the iterator protocol.

```python
numbers = [10, 20, 30]

for number in numbers:
    print(number)
```

Conceptually, this is equivalent to:

```python
numbers = [10, 20, 30]

iterator = iter(numbers)

while True:
    try:
        number = next(iterator)
        print(number)
    except StopIteration:
        break
```

The `for` loop:

1. Obtains an iterator using `iter()`.
2. Calls `next()` to retrieve each element.
3. Executes the loop body.
4. Stops when `StopIteration` is raised.

Python handles `StopIteration` internally in a normal `for` loop.

---

## 4. Iterator Protocol

Python's iterator protocol is based on two special methods:

### `__iter__()`

Returns an iterator object.

### `__next__()`

Returns the next element. Raises `StopIteration` when no more elements are available.

An object implementing both methods can behave as an iterator.

---

## 5. Implementing a Custom Iterator

A custom iterator allows us to define our own iteration logic and maintain state.

```python
class NumberSequence:
    def __init__(self, limit):
        self.limit = limit
        self.current = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.limit:
            raise StopIteration

        value = self.current
        self.current += 1
        return value


numbers = NumberSequence(3)

for number in numbers:
    print(number)
```

Output:

```text
1
2
3
```

### Understanding the implementation

- `self.current` stores the current iteration state.
- `__iter__()` returns the same iterator object.
- `__next__()` checks the termination condition.
- The current value is stored before incrementing the state.
- `StopIteration` signals that iteration is complete.

Without incrementing `self.current`, the iterator would repeatedly return the same value and could cause an infinite loop.

### Limitation of this design

`NumberSequence` is both an iterable and an iterator.

Once exhausted, it cannot independently restart because its state is already at the end.

Resetting the state inside `__iter__()` is not a good general solution. Nested loops could reset shared state and interfere with an outer loop.

### Better design: Separate iterable and iterator

```python
class NumberIterator:
    def __init__(self, limit):
        self.limit = limit
        self.current = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.limit:
            raise StopIteration

        value = self.current
        self.current += 1
        return value


class NumberIterable:
    def __init__(self, limit):
        self.limit = limit

    def __iter__(self):
        return NumberIterator(self.limit)
```

Now each call to `iter()` creates a new iterator with independent state.

```python
numbers = NumberIterable(3)

for outer in numbers:
    print("Outer:", outer)

    for inner in numbers:
        print("Inner:", inner)
```

The outer and inner loops can iterate independently.

---

## 6. Generators

A generator is a special kind of iterator created using a generator function or generator expression.

A generator function contains the `yield` keyword.

Python automatically manages its iterator protocol and execution state.

### Generator function

```python
def number_sequence(limit):
    current = 1

    while current <= limit:
        yield current
        current += 1


numbers = number_sequence(3)

print(next(numbers))
print(next(numbers))
print(next(numbers))
```

Output:

```text
1
2
3
```

Unlike a normal function, a generator function does not execute its body immediately when called.

Calling it creates a generator object. Execution starts when a value is requested.

### `return` vs `yield`

`return` terminates a function and returns a value.

`yield` produces a value and suspends execution, allowing the function to resume later.

```python
def get_numbers():
    return [10, 20, 30]


def generate_numbers():
    yield 10
    yield 20
    yield 30
```

A generator preserves its execution position and local variables between successive calls.

### Generator execution lifecycle

1. The generator object is created.
2. The first `next()` starts execution.
3. Execution continues until a `yield`.
4. The yielded value is returned to the caller.
5. The generator suspends at that point.
6. The next request resumes execution after the previous `yield`.
7. When execution finishes, `StopIteration` is raised.

---

## 7. Generator State

Each generator object maintains independent execution state.

```python
def counter():
    count = 1

    while count <= 3:
        yield count
        count += 1


gen1 = counter()

print(next(gen1))  # 1
print(next(gen1))  # 2

gen2 = counter()

print(next(gen2))  # 1
print(next(gen1))  # 3
```

Output:

```text
1
2
1
3
```

Creating `gen2` does not affect `gen1`.

Each generator has its own execution state.

---

## 8. Generator Expressions and Lazy Evaluation

Generator expressions provide a compact way to create generators.

```python
# List comprehension
squares_list = [x * x for x in range(5)]

# Generator expression
squares_gen = (x * x for x in range(5))
```

| Property | List comprehension | Generator expression |
|---|---|---|
| Syntax | Square brackets | Parentheses |
| Result | List | Generator |
| Evaluation | Eager | Lazy |
| Values | All calculated and stored | Calculated on demand |
| Memory | Stores all results | Retains generator state |

Example:

```python
squares = (x * x for x in range(5))

print(next(squares))  # 0
print(next(squares))  # 1
```

Generator expressions calculate values only when requested.

One subtle detail: the outermost iterable expression is evaluated when the generator expression is created, while the element expressions are evaluated lazily.

---

## 9. Delegating Iteration with `yield from`

`yield from` delegates value production to another iterable or generator.

```python
def first():
    yield 10
    yield 20


def second():
    yield 30
    yield 40


def combined():
    yield from first()
    yield from second()


for value in combined():
    print(value)
```

Output:

```text
10
20
30
40
```

Without `yield from`, we could manually iterate over each generator and yield its values.

```python
def combined():
    for value in first():
        yield value

    for value in second():
        yield value
```

While delegation is active, the outer generator is suspended and the delegated iterator produces values.

---

## 10. Communicating with Generators Using send()

Generators can also receive values from the caller using `send()`.

```python
def receiver():
    value = yield "Ready"
    yield f"Received: {value}"


gen = receiver()

print(next(gen))
print(gen.send(100))
```

Output:

```text
Ready
Received: 100
```

### How it works

- `yield "Ready"` sends a value to the caller.
- The generator suspends at that expression.
- `send(100)` resumes execution and makes the suspended `yield` expression evaluate to `100`.
- The value is assigned to the local variable `value`.

### Important rule

A non-`None` value cannot be sent to a generator that has not started.

The generator must first be started using `next(gen)` or `gen.send(None)`.

`next(gen)` is equivalent to `gen.send(None)` for a generator.

---

## 11. Closing a Generator

A generator can be explicitly terminated using `close()`.

```python
def generator():
    print("Start")
    yield 10

    print("Middle")
    yield 20

    print("End")


gen = generator()

print(next(gen))
gen.close()
```

Output:

```text
Start
10
```

`close()` terminates the suspended generator. It does not resume normal execution through the remaining statements.

Conceptually, Python injects a `GeneratorExit` exception into the suspended generator.

### Cleanup using finally

A `finally` block executes when a generator is closed.

```python
def generator():
    try:
        yield 10
        yield 20
    finally:
        print("Cleanup")


gen = generator()

print(next(gen))
gen.close()
```

Output:

```text
10
Cleanup
```

This is useful when generators manage resources such as files or other external connections.

---

## 12. Practical Applications

### Processing large datasets

A list-based implementation stores all generated values in memory.

```python
def get_records():
    records = []

    for i in range(1_000_001):
        records.append(i)

    return records
```

A generator produces values as requested.

```python
def get_records():
    for i in range(1_000_001):
        yield i
```

### Reading large files

```python
def read_file(file_path):
    with open(file_path, "r") as file:
        for line in file:
            yield line
```

This avoids loading the entire file into memory.

The file remains open while the generator is suspended inside the `with` block. When iteration finishes or the generator is closed, the context manager handles cleanup.

### Data processing pipelines

```python
def numbers():
    for number in range(1, 11):
        yield number


def even_numbers(values):
    for value in values:
        if value % 2 == 0:
            yield value


def squares(values):
    for value in values:
        yield value * value


result = squares(even_numbers(numbers()))

for value in result:
    print(value)
```

Output:

```text
4
16
36
64
100
```

Each stage produces values lazily, avoiding the need to create intermediate lists.

---

## 13. Common Pitfalls

| Pitfall | Explanation |
|---|---|
| Reusing an exhausted generator | It does not restart automatically. |
| Calling `len()` | Generators generally do not support `len()`. |
| Indexing | Generators do not support normal indexing. |
| Iterating twice | The second iteration produces no values if exhausted. |
| Assuming immediate execution | Generator functions execute when iteration starts. |
| Holding resources | A suspended generator can keep files or other resources open. |
| Sending a value before starting | A non-`None` value causes `TypeError`. |

---

## 14. Iterator vs Generator

Every generator is an iterator, but not every iterator is a generator.

| Feature | Custom iterator | Generator |
|---|---|---|
| Implementation | Class | Function with `yield` |
| State management | Usually manual | Automatically preserved |
| `__iter__()` | Implemented manually | Provided automatically |
| `__next__()` | Implemented manually | Provided automatically |
| Complexity | More code | Usually simpler |

---

## 15. Knowledge Check

### Question 1: Generator execution

```python
def generator():
    print("A")
    yield 1
    print("B")
    yield 2
    print("C")


gen = generator()

print(next(gen))
print(next(gen))
```

What is the output? Why does `"C"` not print?

### Question 2: Exhaustion

```python
def generator():
    for i in range(3):
        yield i


gen = generator()

for value in gen:
    print(value)

for value in gen:
    print(value)
```

Why does the second loop produce no output?

### Question 3: List conversion

```python
def generator():
    yield 10
    yield 20


gen = generator()

print(list(gen))
print(list(gen))
```

Predict both outputs and explain why they differ.

### Question 4: Closing a generator

```python
def generator():
    print("Start")
    yield 10
    print("Middle")
    yield 20
    print("End")


gen = generator()

print(next(gen))
gen.close()
```

What is the output? Does `"Middle"` or `"End"` execute?

### Question 5: Cleanup

```python
def generator():
    try:
        yield 10
        yield 20
    finally:
        print("Cleanup")


gen = generator()

print(next(gen))
gen.close()
```

Why does `"Cleanup"` execute even though the generator was not exhausted naturally?

### Question 6: Combined execution

```python
def generator():
    print("A")
    yield 1

    try:
        print("B")
        yield 2
    finally:
        print("C")

    print("D")
    yield 3


gen = generator()

print(next(gen))
print(next(gen))
gen.close()
```

Predict the complete output and explain why `"D"` does not execute.

---

## 16. Key Takeaways

- An iterable provides an iterator.
- An iterator maintains state and produces values through `next()`.
- The iterator protocol consists of `__iter__()` and `__next__()`.
- `StopIteration` signals that an iterator is exhausted.
- A `for` loop handles iterator exhaustion automatically.
- A generator is a special kind of iterator.
- `yield` suspends execution and preserves state.
- Generator expressions provide lazy evaluation.
- `yield from` delegates iteration.
- `send()` enables bidirectional communication.
- `close()` terminates a generator and allows cleanup through `finally`.
- Generators are useful for streaming, large datasets, file processing and data pipelines.
