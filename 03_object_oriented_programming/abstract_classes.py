from abc import ABC, abstractmethod

class Payment(ABC):

    def validate_amount(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

    @abstractmethod
    def pay(self, amount):
        pass

class CreditCardPayment(Payment):

    def pay(self, amount):
        self.validate_amount(amount)
        print(f"Credit Card payment successfull: ${amount}")

class UPIPayment(Payment):

    def pay(self, amount):
        self.validate_amount(amount)
        print(f"UPI payment successful: ${amount}")


payment1 = CreditCardPayment()
payment2 = UPIPayment()

payment1.pay(1000)
payment2.pay(500)

print(Payment.__abstractmethods__)
