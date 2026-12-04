# Build a command-line ATM / Bank Account simulator starting with an initial balance of ₹1000.00. Keep displaying the menu inside a while True: loop until the user chooses to exit:

# === Bank Account Menu ===
# 1. Check Balance
# 2. Deposit Money
# 3. Withdraw Money
# 4. Exit

balance: float = 1000.00

while True:
    choice: str = input(
        "\n=== Bank Account Menu ===\n"
        "1. Check Balance\n"
        "2. Deposit Money\n"
        "3. Withdraw Money\n"
        "4. Exit\n"
        "Choose an option (1-4): "
    ).strip()

    if choice == "4":
        print("Thank you for banking with us. Goodbye!")
        break

    if choice not in ("1", "2", "3"):
        print("Invalid choice! Please select 1-4.")
        continue

    if choice == "1":
        print(f"Current Balance: ₹{balance:.2f}")
    elif choice == "2":
        amount: float = float(input("Enter amount to deposit: "))
        if amount <= 0:
            print("Invalid amount: deposit must be greater than ₹0.")
        else:
            balance += amount
            print(f"Deposited ₹{amount:.2f}. Updated Balance: ₹{balance:.2f}")
    elif choice == "3":
        amount: float = float(input("Enter amount to withdraw: "))
        if amount <= 0:
            print("Invalid amount: withdrawal must be greater than ₹0.")
        elif amount > balance:
            print(f"Insufficient funds! Available Balance: ₹{balance:.2f}")
        else:
            balance -= amount
            print(f"Withdrew ₹{amount:.2f}. Updated Balance: ₹{balance:.2f}")
