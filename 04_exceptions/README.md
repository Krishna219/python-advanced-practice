# 04 — Exception Handling

## 1. Introduction to Exceptions

An exception is an event that occurs during program execution and disrupts the normal flow of instructions.

Python provides exception handling mechanisms to detect, handle and recover from runtime errors without unnecessarily terminating the application.

### Syntax Errors versus Runtime Exceptions

**Syntax errors** occur when Python cannot parse code because it violates the language syntax.

```python
if True
    print("Hello")
```

Python raises `SyntaxError` because the colon is missing.

**Runtime exceptions** occur during execution when an operation cannot be completed.

```python
numbers = [10, 20, 30]
print(numbers[5])
```

Python raises `IndexError` because the requested index is outside the valid range.

| Syntax Error | Runtime Exception |
|---|---|
| Detected during parsing | Occurs during execution |
| Code cannot execute normally | Execution has already started |
| Example: missing colon | Example: invalid list index |

## 2. Python Exception Hierarchy

Python exceptions are organized into a class hierarchy.

```text
BaseException
├── SystemExit
├── KeyboardInterrupt
├── GeneratorExit
└── Exception
    ├── ArithmeticError
    │   ├── ZeroDivisionError
    │   ├── OverflowError
    │   └── FloatingPointError
    ├── LookupError
    │   ├── IndexError
    │   └── KeyError
    ├── TypeError
    ├── ValueError
    ├── AttributeError
    ├── NameError
    ├── FileNotFoundError
    └── RuntimeError
```

### Common Built-in Exceptions

| Exception | Meaning | Example |
|---|---|---|
| `TypeError` | Operation applied to an inappropriate type | `"10" + 5` |
| `ValueError` | Correct type but invalid value | `int("abc")` |
| `IndexError` | Sequence index out of range | `numbers[10]` |
| `KeyError` | Dictionary key not found | `data["missing"]` |
| `AttributeError` | Requested attribute does not exist | Accessing an undefined object attribute |
| `ZeroDivisionError` | Division by zero | `10 / 0` |
| `FileNotFoundError` | Requested file does not exist | Opening a missing file |

Most application-level exceptions inherit from `Exception`.

`BaseException` also includes system-level exceptions such as `KeyboardInterrupt` and `SystemExit`. Application code should generally catch `Exception` rather than `BaseException`.

## 3. Basic Exception Handling

Python uses `try` and `except` to handle exceptions.

```python
try:
    result = 10 / 0

except ZeroDivisionError:
    print("Cannot divide by zero")
```

When an exception occurs inside the `try` block:

1. Python stops executing the remaining statements in that block.
2. It searches for a matching exception handler.
3. The matching `except` block executes.
4. Execution continues after the try/except structure if the exception is handled.

### Multiple Exception Handlers

Different exception types can be handled separately.

```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number

except ValueError:
    print("Please enter a valid integer")

except ZeroDivisionError:
    print("Number cannot be zero")

except Exception:
    print("Unexpected error occurred")
```

### Exception Handler Ordering

Exception handlers are evaluated from top to bottom.

More specific exception types should be placed before their broader parent classes.

```python
class ApplicationError(Exception):
    pass


class ValidationError(ApplicationError):
    pass


class BatteryError(ValidationError):
    pass


try:
    raise BatteryError("Invalid battery capacity")

except BatteryError:
    print("Battery error")

except ValidationError:
    print("Validation error")

except ApplicationError:
    print("Application error")

except Exception:
    print("Unexpected error")
```

If `ApplicationError` were placed first, it would also catch `BatteryError`, because `BatteryError` inherits from it.

## 4. The `try`, `except`, `else` and `finally` Blocks

Python provides four blocks for structured exception handling.

| Block | Execution |
|---|---|
| `try` | Contains potentially failing operations |
| `except` | Executes when a matching exception occurs |
| `else` | Executes only when the try block completes without an exception |
| `finally` | Executes regardless of whether an exception occurs |

### Example

```python
def divide(a, b):
    try:
        result = a / b

    except ZeroDivisionError:
        print("Cannot divide by zero")

    else:
        print(f"Result: {result}")

    finally:
        print("Division operation completed")


divide(10, 2)
print("---")
divide(10, 0)
```

Output:

```text
Result: 5.0
Division operation completed
---
Cannot divide by zero
Division operation completed
```

### Understanding `else`

The `else` block runs only when the entire `try` block completes successfully.

If an exception occurs and is handled by `except`, the `else` block is skipped.

### Understanding `finally`

The `finally` block executes whether the operation succeeds or fails.

It is commonly used for cleanup operations such as:

- Closing files.
- Releasing resources.
- Closing connections.
- Releasing locks.

### `return` and `finally`

A `finally` block executes even when a `return` statement is encountered in the `try` or `except` block.

```python
def process():
    try:
        return "Try"

    finally:
        print("Finally")


print(process())
```

Output:

```text
Finally
Try
```

However, a return inside `finally` overrides a pending return value.

```python
def process():
    try:
        return "Try"

    finally:
        return "Finally"


print(process())
```

Output:

```text
Finally
```

**Best practice:** Avoid `return`, `break` or `continue` inside `finally`, because they can suppress pending return values and exceptions.

## 5. Explicitly Raising Exceptions

Python allows developers to raise exceptions explicitly using `raise`.

This is useful when application-specific validation rules are violated.

```python
def calculate_discount(price, discount):
    if price < 0:
        raise ValueError("Price cannot be negative")

    if discount < 0 or discount > 100:
        raise ValueError("Discount must be between 0 and 100")

    return price * (1 - discount / 100)


print(calculate_discount(1000, 10))
```

Output:

```text
900.0
```

If an invalid discount is supplied, Python raises `ValueError`.

### Handling Explicitly Raised Exceptions

```python
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")

    if amount > balance:
        raise ValueError("Insufficient balance")

    return balance - amount


try:
    new_balance = withdraw(5000, 6000)
    print("New balance:", new_balance)

except ValueError as error:
    print("Transaction failed:", error)

print("Application continues")
```

Output:

```text
Transaction failed: Insufficient balance
Application continues
```

The assignment to `new_balance` never completes because the function raises an exception before returning.

### Capturing Exception Objects

The `as` keyword captures the exception object.

```python
try:
    int("abc")

except ValueError as error:
    print(type(error))
    print(str(error))
```

- `error` refers to the exception object.
- `type(error)` identifies its exception class.
- `str(error)` returns its message.

## 6. Custom Exceptions

Built-in exceptions cover common programming errors. However, applications often need domain-specific exceptions.

Custom exceptions allow developers to communicate application-level failures clearly.

### Defining a Custom Exception

```python
class InvalidBatteryCapacityError(Exception):
    pass


def calculate_range(capacity, efficiency):
    if capacity <= 0:
        raise InvalidBatteryCapacityError("Battery capacity must be positive")

    return capacity * efficiency


try:
    estimated_range = calculate_range(-60, 6)

except InvalidBatteryCapacityError as error:
    print(f"Battery input error: {error}")
```

Custom exceptions normally inherit from `Exception`.

### Custom Exception Hierarchy

Related application exceptions can share a common parent class.

```python
class EVAssistantError(Exception):
    pass


class InvalidBatteryCapacityError(EVAssistantError):
    pass


class InvalidChargingTariffError(EVAssistantError):
    pass
```

A caller can catch individual exceptions:

```python
except InvalidBatteryCapacityError:
    print("Invalid battery capacity")
```

Or catch all exceptions belonging to the application:

```python
except EVAssistantError:
    print("EV application error")
```

### Why Use Custom Exceptions?

- Communicate domain-specific failures.
- Separate application errors from generic Python errors.
- Allow callers to handle different failure categories independently.
- Create a structured exception hierarchy.
- Improve debugging and maintainability.

## 7. Exception Chaining

Exception chaining preserves the relationship between an original exception and a new exception raised while handling it.

Consider a conversion operation:

```python
def calculate():
    try:
        value = int("abc")

    except ValueError:
        raise RuntimeError("Calculation failed")
```

The conversion raises `ValueError`. While handling it, the function raises a new `RuntimeError`.

Python automatically preserves the original exception as the context of the new exception.

### Understanding `__context__`

`__context__` refers to the exception that was being handled when the new exception occurred.

```python
def calculate():
    try:
        value = int("abc")

    except ValueError:
        raise RuntimeError("Calculation failed")


try:
    calculate()

except RuntimeError as error:
    print(type(error).__name__)
    print(type(error.__context__).__name__)
```

Output:

```text
RuntimeError
ValueError
```

### Explicit Exception Chaining Using `from`

The `raise ... from ...` syntax explicitly establishes the original exception as the cause of the new exception.

```python
def calculate():
    try:
        value = int("abc")

    except ValueError as error:
        raise RuntimeError("Calculation failed") from error
```

Now Python records:

- `__context__`: the original exception being handled.
- `__cause__`: the explicitly identified original exception.

Both refer to the original `ValueError` in this example.

### Inspecting Context and Cause

```python
try:
    int("abc")

except ValueError as original:
    try:
        raise RuntimeError("Processing failed") from original

    except RuntimeError as new_error:
        print(type(new_error).__name__)
        print(type(new_error.__context__).__name__)
        print(type(new_error.__cause__).__name__)
```

Output:

```text
RuntimeError
ValueError
ValueError
```

### `raise` versus `raise from`

| Syntax | Behaviour |
|---|---|
| `raise` | Re-raises the currently handled exception |
| `raise NewError(...)` | Raises a new exception |
| `raise NewError(...) from error` | Explicitly establishes the original exception as the cause |
| `raise NewError(...) from None` | Suppresses the original exception context in the displayed traceback |

### Suppressing Exception Context Using `from None`

```python
try:
    int("abc")

except ValueError:
    raise RuntimeError("Processing failed") from None
```

`from None` suppresses the display of the previous exception context in the normal traceback.

It does not undo the original exception or mean that the original error never occurred.

## 8. Practical Application Example

The following example combines input conversion, validation, custom exceptions and exception chaining.

```python
class InvalidBatteryCapacityError(Exception):
    pass


def calculate_range(capacity, efficiency):
    try:
        capacity = float(capacity)
        efficiency = float(efficiency)

    except ValueError as error:
        raise InvalidBatteryCapacityError("Battery inputs must be numeric") from error

    if capacity <= 0:
        raise InvalidBatteryCapacityError("Battery capacity must be positive")

    if efficiency <= 0:
        raise ValueError("Efficiency must be positive")

    return capacity * efficiency


try:
    estimated_range = calculate_range("sixty", 6)
    print(f"Estimated range: {estimated_range} km")

except InvalidBatteryCapacityError as error:
    print(f"Input validation failed: {error}")
```

The application provides a meaningful domain-specific error while preserving the original conversion error for debugging.

## 9. Exception Handling Best Practices

| Practice | Reason |
|---|---|
| Catch specific exceptions | Avoid hiding unrelated failures |
| Avoid bare `except:` | Can catch system-level exceptions |
| Avoid silently swallowing exceptions | Preserve visibility into failures |
| Use custom exceptions | Communicate domain-specific problems |
| Use exception chaining | Preserve the original technical cause |
| Keep try blocks narrow | Avoid catching errors from unrelated operations |
| Use `finally` for cleanup | Ensure resources are released |
| Avoid returning from `finally` | Prevent suppression of pending returns or exceptions |
| Avoid using exceptions for ordinary control flow | Keep application logic clear |

### When Not to Catch Exceptions

Do not catch an exception merely to make the program continue.

If the application cannot recover meaningfully, allow the exception to propagate to an appropriate higher-level handler.

Broad exception handling can be appropriate at application boundaries, such as a request handler or command-line entry point, where errors can be logged and translated into a suitable response.

## 10. Knowledge Checks

Predict the output before executing each example.

### Quiz 1 — Basic Exception Flow

**Q1.**

```python
values = [10, 20, 30]

try:
    print(values[1])
    print(values[5])
    print("Inside try completed")

except IndexError:
    print("Index error handled")

except Exception:
    print("Generic exception handled")

print("Program completed")
```

Predict the exact output.

**Q2.**

What happens if `except Exception` is placed before `except IndexError`?

Explain the handler ordering rule.

### Quiz 2 — `else`, `finally` and Return

**Q1.**

```python
def process():
    try:
        print("A")
        result = 10 / 0
        print("B")

    except ZeroDivisionError:
        print("C")
        return "D"

    else:
        print("E")

    finally:
        print("F")


output = process()
print(output)
```

Predict the exact output.

Explain why `finally` executes and `else` does not.

**Q2.**

```python
def process():
    try:
        return "Try"

    finally:
        return "Finally"


print(process())
```

Which return value reaches the caller? Explain why.

### Quiz 3 — Custom Exceptions and Inheritance

```python
class ApplicationError(Exception):
    pass


class ValidationError(ApplicationError):
    pass


class BatteryError(ValidationError):
    pass


try:
    raise BatteryError("Invalid battery capacity")

except ApplicationError:
    print("Application error")

except ValidationError:
    print("Validation error")

except BatteryError:
    print("Battery error")
```

1. Which handler executes?
2. Why does Python select that handler?
3. Reorder the handlers to catch each exception at the most specific level.

### Quiz 4 — Exception Chaining

```python
def calculate():
    try:
        value = int("abc")

    except ValueError:
        raise RuntimeError("Calculation failed")


try:
    calculate()

except RuntimeError as error:
    print(type(error).__name__)
    print(type(error.__context__).__name__)
    print(error.__cause__)
```

Predict the three output lines.

Explain the difference between `__context__` and `__cause__`.

### Quiz 5 — Practical Exception Handling

Consider an application that accepts battery capacity and efficiency as user inputs.

1. Which exception would you raise if the input cannot be converted to a number?
2. Would you use a built-in or custom exception for an invalid battery capacity? Explain.
3. Why might you use `raise CustomError(...) from error`?
4. Where would you place a broad `except Exception` handler in an application?

## Learning Objective

Develop a strong understanding of Python exception handling, including built-in exception types, exception hierarchy, structured handling, explicit exception raising, custom exceptions and exception chaining.

Understand how Python propagates exceptions, how exception handlers are selected, and how `try`, `except`, `else` and `finally` interact.
