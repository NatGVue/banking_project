# ---------------------------------------------------------
# This application supports deposits, withdrawals, and transfers
# and saves all changes to a text file immediately.
# ---------------------------------------------------------

import banking_logic

def main():
    filename = 'accounts.txt'
    accounts = banking_logic.load_accounts(filename)
    
    print("Welcome to the Personal Bank Tracker!")
    
    running = True
    while running:
        print("\n--- Main Menu ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Transfer")
        print("4. View Balances")
        print("5. Exit")
        
        choice = input("Select an option (1-5): ").strip()
        
        if choice == '1':
            # Option 1: Deposit (Looping account check)
            acc = banking_logic.get_valid_account(accounts)
            amt = banking_logic.get_valid_amount()
            accounts[acc] += amt
            banking_logic.save_accounts(filename, accounts)
            banking_logic.log_transaction((f"Deposit to {acc}"), amt)
            print(f"Successfully deposited ${amt:,.2f} into {acc}.")

        elif choice == '2':
            # Option 2: Withdraw (Looping account check)
            acc = banking_logic.get_valid_account(accounts)
            amt = banking_logic.get_valid_amount()
            if amt > accounts[acc]:
                print("WARNING: Insufficient funds. Transaction cancelled.")
            else:
                accounts[acc] -= amt
                banking_logic.save_accounts(filename, accounts)
                banking_logic.log_transaction(f"Withdrawal from {acc}", amt)
                print(f"Successfully withdrew ${amt:,.2f} from {acc}.")

        elif choice == '3':
            # Option 3: Transfer (Looping account checks for both)
            from_acc = banking_logic.get_valid_account(accounts, "Transfer FROM: ")
            to_acc = banking_logic.get_valid_account(accounts, "Transfer TO: ")
            amt = banking_logic.get_valid_amount()
            
            if amt > accounts[from_acc]:
                print("WARNING: Insufficient funds for transfer. Transaction cancelled.")
            else:
                accounts[from_acc] -= amt
                accounts[to_acc] += amt
                banking_logic.save_accounts(filename, accounts)
                banking_logic.log_transaction(f"Transfer {from_acc} to {to_acc}", amt)
                print(f"Successfully transferred ${amt:,.2f} from {from_acc} to {to_acc}.")

        elif choice == '4':
            # Option 4: View Balances
            banking_logic.view_balances(accounts)

        elif choice == '5':
            # Option 5: Exit
            banking_logic.save_accounts(filename, accounts)
            print("Data saved. Goodbye!")
            running = False
        
        else:
            print("Invalid choice. Please pick 1-5.")

if __name__ == "__main__":
    main()