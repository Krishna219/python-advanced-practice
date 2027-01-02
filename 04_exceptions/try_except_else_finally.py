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
