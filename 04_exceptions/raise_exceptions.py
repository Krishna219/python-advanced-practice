def calculate_discount(price, discount):
    if price < 0:
        raise ValueError("Price cannot be negative")

    if discount < 0 or discount > 100:
        raise ValueError("Discount must be between 0 and 100")

    return price * (1 - discount / 100)

try:
    discount1 = calculate_discount(1000, 10) 
    print(discount1)
    discount2 = calculate_discount(1000, 150)
    print(discount2)
except ValueError as error:
    print(f"Invalid discount:{error}")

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
