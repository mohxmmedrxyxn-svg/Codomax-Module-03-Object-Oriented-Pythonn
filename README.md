# CODOMAX Internship - Module 03: Object-Oriented Python

## Project: Python Banking System

A menu-driven Python application that demonstrates Object-Oriented Programming (OOP). Users can create Savings or Current accounts, deposit money, withdraw money, view account details, and view transaction history.

## Module objectives covered

- Classes and objects
- Constructors and methods
- Encapsulation
- Inheritance
- Polymorphism
- Abstraction
- Clean code and separation of responsibilities

## Features

1. Create a Savings or Current account.
2. Deposit money into an account.
3. Withdraw money according to the account's rules.
4. Display account details and current balance.
5. View transaction history with date, type, amount, and resulting balance.
6. Validate invalid amounts and unknown account numbers.

## OOP concepts used

| Concept | Implementation |
|---|---|
| Class and object | `Bank`, `BankAccount`, `SavingsAccount`, `CurrentAccount`, and `Transaction` |
| Constructor | `__init__()` initializes account and transaction objects |
| Encapsulation | `BankAccount` stores balance in the private attribute `__balance`; access is provided through the `balance` property |
| Inheritance | `SavingsAccount` and `CurrentAccount` inherit from `BankAccount` |
| Polymorphism | Both account subclasses implement `withdraw()` with different rules |
| Abstraction | `BankAccount` is an abstract class with abstract methods `withdraw()` and `account_type()` |

## Requirements

- Python 3.8 or later
- No external packages required

## How to run

1. Download or clone this repository.
2. Open the project folder in VS Code or a terminal.
3. Run:

```bash
python banking_system.py
```

On some Windows installations, use:

```bash
py banking_system.py
```

## Sample workflow

1. Select `1` and create a Savings account with an opening balance of `2000`.
2. Note the generated account number (for example, `ACC1001`).
3. Select `2` to deposit money.
4. Select `3` to withdraw an amount while maintaining the Savings minimum balance of Rs. 500.
5. Select `4` to view account details.
6. Select `5` to view transaction history.

A Current account allows withdrawals up to its available balance. The Savings account enforces a minimum balance of Rs. 500.

## Project structure

```text
CODOMAX_Module_03_OOP_Banking_System/
├── banking_system.py
├── README.md
└── CLASS_DIAGRAM.md
```

## Limitations

This is an educational console-based demonstration. Account data is stored in memory and is cleared when the program exits. It is not connected to a real bank or payment system.
