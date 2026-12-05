
from abc import ABC, abstractmethod

# Abstract class
class BankAccount(ABC):

    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance  # Private variable

    # Encapsulation: controlled access to balance
    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful.")
        else:
            print("Enter a valid deposit amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a valid withdrawal amount.")
        elif amount > self.__balance:
            print("Insufficient balance.")
        else:
            self.__balance -= amount
            print("Withdrawal successful.")

    # Abstraction
    @abstractmethod
    def account_type(self):
        pass


# Child class
class SavingsAccount(BankAccount):

    def account_type(self):
        return "Savings Account"


# Create an object
account = SavingsAccount("Aditya", 5000)

print("Account Holder:", account.owner)
print("Account Type:", account.account_type())
print("Initial Balance:", account.get_balance())

account.deposit(1500)
account.withdraw(1000)

print("Final Balance:", account.get_balance())
