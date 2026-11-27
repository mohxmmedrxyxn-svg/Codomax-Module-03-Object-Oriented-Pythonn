# Class Diagram - Python Banking System

```mermaid
classDiagram
    class Transaction {
        +timestamp
        +transaction_type
        +amount
        +balance_after
        +__str__()
    }

    class BankAccount {
        <<abstract>>
        +account_number
        +holder_name
        -balance
        #transactions
        +deposit(amount)
        +withdraw(amount)*
        +account_type()*
        +transaction_history()
        +display_details()
    }

    class SavingsAccount {
        +MINIMUM_BALANCE
        +withdraw(amount)
        +account_type()
    }

    class CurrentAccount {
        +withdraw(amount)
        +account_type()
    }

    class Bank {
        +name
        -accounts
        +create_account(holder_name, account_type, opening_balance)
        +get_account(account_number)
    }

    BankAccount <|-- SavingsAccount
    BankAccount <|-- CurrentAccount
    Bank "1" o-- "0..*" BankAccount : manages
    BankAccount "1" *-- "0..*" Transaction : records
```

## Relationship explanation

- `SavingsAccount` and `CurrentAccount` inherit common account functionality from the abstract `BankAccount` class.
- `Bank` manages multiple account objects.
- Each `BankAccount` maintains its own list of `Transaction` records.
- The subclasses provide their own withdrawal rules, demonstrating polymorphism.
