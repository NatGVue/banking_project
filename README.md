# Personal Bank Tracker

Personal Bank Tracker is a command-line Python application for managing balances across three bank accounts: savings, checking, and money market. It allows users to deposit, withdraw, transfer funds, and review their balances through a simple interactive menu. Successful transactions are automatically saved to persistent files so account activity is retained between sessions. The project demonstrates basic Python file handling, input validation, account management, and transaction logging in a practical banking example.

## Features

- Deposit money into an account
- Withdraw money with insufficient-funds protection
- Transfer money between accounts
- View all current balances
- Save account balances immediately after successful transactions
- Record successful deposits, withdrawals, and transfers in a transaction history
- Validate account names and monetary amounts entered by the user

## Requirements

- Python 3

No third-party packages are required.

## Running the Application

From the project directory, run:

```bash
python bank.py
```

The application opens a menu with the following options:

```text
1. Deposit
2. Withdraw
3. Transfer
4. View Balances
5. Exit
```

Enter `1` through `5` to choose an operation. Account names are case-insensitive and may include `savings`, `checking`, or `money market`.

## Data Files

### `accounts.txt`

Account balances are loaded from `accounts.txt` when the application starts. This file uses one account per line:

```text
savings:100.0
checking:500.0
money market:0.0
```

If `accounts.txt` does not exist, the application creates an initial in-memory balance of `0.0` for each account. Balances are written to the file after successful deposits, withdrawals, transfers, and when the application exits.

### `transaction_history.txt`

Successful transactions are appended to `transaction_history.txt`. Each entry includes the transaction type or transfer accounts and the amount:

```text
Deposit to savings: $600.00
Transfer savings to checking: $500.00
```

## Input Validation

- Account names must match one of the supported account types.
- Monetary amounts must be numeric.
- Negative amounts are rejected.
- Withdrawals and transfers are cancelled if the source account has insufficient funds.

## Project Files

- `bank.py` contains the command-line menu and application loop.
- `banking_logic.py` contains account loading and saving, transaction logging, input validation, and balance display functions.
- `accounts.txt` stores the current account balances.
- `transaction_history.txt` stores a log of successful transactions.
