"""
CODOMAX Internship - Module 03: Object-Oriented Python
A command-line banking system demonstrating core OOP principles.
"""

from abc import ABC, abstractmethod
from datetime import datetime
from decimal import Decimal, InvalidOperation


class Transaction:
    """Stores one transaction record."""

    def __init__(self, transaction_type, amount, balance_after):
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transaction_type = transaction_type
        self.amount = amount
        self.balance_after = balance_after

    def __str__(self):
        return (
            f"{self.timestamp} | {self.transaction_type:<10} | "
            f"Amount: Rs. {self.amount:.2f} | Balance: Rs. {self.balance_after:.2f}"
        )


class BankAccount(ABC):
    """Abstract base class shared by all account types."""

    def __init__(self, account_number, holder_name, opening_balance=Decimal("0.00")):
        self.account_number = account_number
        self.holder_name = holder_name
        self.__balance = Decimal(opening_balance).quantize(Decimal("0.01"))
        self._transactions = []
        if self.__balance > 0:
            self._record("Opening", self.__balance)

    @property
    def balance(self):
        """Read-only access to the private account balance."""
        return self.__balance

    def _record(self, transaction_type, amount):
        self._transactions.append(
            Transaction(transaction_type, amount, self.__balance)
        )

    def deposit(self, amount):
        amount = Decimal(amount).quantize(Decimal("0.01"))
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self.__balance += amount
        self._record("Deposit", amount)

    @abstractmethod
    def withdraw(self, amount):
        """Each account type defines its own withdrawal rules."""
        raise NotImplementedError

    @abstractmethod
    def account_type(self):
        raise NotImplementedError

    def transaction_history(self):
        return list(self._transactions)

    def display_details(self):
        print(f"\nAccount type : {self.account_type()}")
        print(f"Account no.  : {self.account_number}")
        print(f"Holder name  : {self.holder_name}")
        print(f"Balance      : Rs. {self.balance:.2f}")


class SavingsAccount(BankAccount):
    """Savings account that must maintain a minimum balance."""

    MINIMUM_BALANCE = Decimal("500.00")

    def account_type(self):
        return "Savings"

    def withdraw(self, amount):
        amount = Decimal(amount).quantize(Decimal("0.01"))
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if self.balance - amount < self.MINIMUM_BALANCE:
            raise ValueError(
                f"Insufficient funds. Savings account must maintain "
                f"Rs. {self.MINIMUM_BALANCE:.2f}."
            )
        self._BankAccount__balance -= amount
        self._record("Withdraw", amount)


class CurrentAccount(BankAccount):
    """Current account that permits withdrawal up to its available balance."""

    def account_type(self):
        return "Current"

    def withdraw(self, amount):
        amount = Decimal(amount).quantize(Decimal("0.01"))
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        self._BankAccount__balance -= amount
        self._record("Withdraw", amount)


class Bank:
    """Manages account creation and account lookup."""

    def __init__(self, name):
        self.name = name
        self._accounts = {}

    def create_account(self, holder_name, account_type, opening_balance):
        account_number = f"ACC{len(self._accounts) + 1001}"
        opening_balance = Decimal(opening_balance)
        if account_type.lower() == "savings":
            account = SavingsAccount(account_number, holder_name, opening_balance)
        elif account_type.lower() == "current":
            account = CurrentAccount(account_number, holder_name, opening_balance)
        else:
            raise ValueError("Account type must be Savings or Current.")
        self._accounts[account_number] = account
        return account

    def get_account(self, account_number):
        account = self._accounts.get(account_number)
        if account is None:
            raise ValueError("Account not found.")
        return account


def read_amount(prompt):
    try:
        amount = Decimal(input(prompt).strip())
        if not amount.is_finite():
            raise ValueError
        return amount
    except (InvalidOperation, ValueError):
        raise ValueError("Please enter a valid numeric amount.")


def main():
    bank = Bank("CODOMAX Demo Bank")
    print(f"Welcome to {bank.name}")

    while True:
        print("\n1. Create account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. View account details")
        print("5. View transaction history")
        print("6. Exit")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                name = input("Account holder name: ").strip()
                if not name:
                    raise ValueError("Name cannot be empty.")
                kind = input("Account type (Savings/Current): ").strip()
                opening = read_amount("Opening balance (Rs.): ")
                if opening < 0:
                    raise ValueError("Opening balance cannot be negative.")
                account = bank.create_account(name, kind, opening)
                print(f"Account created successfully. Account number: {account.account_number}")

            elif choice in {"2", "3", "4", "5"}:
                number = input("Enter account number: ").strip()
                account = bank.get_account(number)

                if choice == "2":
                    amount = read_amount("Deposit amount (Rs.): ")
                    account.deposit(amount)
                    print(f"Deposit successful. New balance: Rs. {account.balance:.2f}")
                elif choice == "3":
                    amount = read_amount("Withdrawal amount (Rs.): ")
                    account.withdraw(amount)
                    print(f"Withdrawal successful. New balance: Rs. {account.balance:.2f}")
                elif choice == "4":
                    account.display_details()
                else:
                    print("\nTRANSACTION HISTORY")
                    history = account.transaction_history()
                    if not history:
                        print("No transactions recorded.")
                    else:
                        for item in history:
                            print(item)

            elif choice == "6":
                print("Thank you for using the banking system.")
                break
            else:
                print("Invalid option. Please choose 1 to 6.")

        except (ValueError, InvalidOperation) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
