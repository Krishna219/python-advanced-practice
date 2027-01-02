class BankAccount:
    def __init__(self, accountNumber, balance):       
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")

        self.__balance = balance
        self._accountNumber = accountNumber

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

    @property
    def acnumber(self):
        return self._accountNumber

    @acnumber.setter
    def acnumber(self, accountNumber):
        self._accountNumber = accountNumber       

account = BankAccount("ABC001", 10000)

account.deposit(2000)
account.withdraw(3000)

print(account.get_balance())
print(account._BankAccount__balance) # name mangling

print(account.acnumber)
account.acnumber = "XYX020"
print(account.acnumber)
