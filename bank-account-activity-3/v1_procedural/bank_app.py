def main():
    balance = 1000
    transactions = []

    while True:
        print("\n--- Bank Account Menu ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Show Transactions")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                amount = float(input("Enter deposit amount: "))
                if amount <= 0:
                    print("Error: Amount must be positive.")
                else:
                    balance += amount
                    transactions.append(f"Deposit: +{amount:.2f}")
                    print(f"Deposited {amount:.2f}. New balance: {balance:.2f}")
            except ValueError:
                print("Error: Invalid number.")

        elif choice == "2":
            try:
                amount = float(input("Enter withdrawal amount: "))
                if amount <= 0:
                    print("Error: Amount must be positive.")
                elif amount > balance:
                    print("Error: Insufficient funds.")
                else:
                    balance -= amount
                    transactions.append(f"Withdraw: -{amount:.2f}")
                    print(f"Withdrew {amount:.2f}. New balance: {balance:.2f}")
            except ValueError:
                print("Error: Invalid number.")

        elif choice == "3":
            print(f"Current balance: {balance:.2f}")

        elif choice == "4":
            if transactions:
                print("\nTransaction History:")
                for t in transactions:
                    print("  " + t)
            else:
                print("No transactions yet.")

        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()
