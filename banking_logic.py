import os

def load_accounts(filename):
    accounts = {"savings": 0.0, "checking": 0.0, "money market": 0.0}
    if os.path.exists(filename):
        try:
            with open(filename, mode='r') as file:
                for line in file:
                    if ":" in line:
                        name, balance = line.split(":")
                        accounts[name.strip().lower()] = float(balance.strip())
        except (ValueError, IndexError):
            print("Warning: Could not read some data from the file.")
    return accounts

def save_accounts(filename, accounts):
    try:
        with open(filename, mode='w') as file:
            for acc_type, balance in accounts.items():
                file.write(f"{acc_type}:{balance}\n")
    except Exception as e:
        print(f"Error saving data: {e}")

def log_transaction(description, amount):
    try:
        with open("transaction_history.txt", mode='a') as file:
            file.write(f"{description}: ${amount:,.2f}\n")
    except Exception as e:
        print(f"Error logging history: {e}")

def get_valid_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount < 0:
                print("Amount cannot be negative.")
                continue
            return amount
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

def get_valid_account(accounts, prompt="Enter account (savings/checking/money market): "):
    while True:
        acc = input(prompt).lower().strip()
        if acc in accounts:
            return acc
        print(f"'{acc}' is not a valid account type. Please try again.")

def view_balances(accounts):
    print("\n--- Current Bank Balances ---")
    for acc_type, balance in accounts.items():
        print(f"{acc_type.title()}: ${balance:,.2f}")