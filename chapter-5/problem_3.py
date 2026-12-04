# Build a repeating calculator menu inside a while True: loop that keeps running until the user chooses to exit:

# === Simple Calculator ===
# 1. Add
# 2. Subtract
# 3. Multiply
# 4. Divide
# 5. Exit
# Use code with caution.

# Requirements & Edge Cases to Handle

# 1. Exit first (choice == "5"): Print "Exiting calculator. Goodbye!" and use break immediately (before asking for numbers!).

# 2. Invalid menu choice: If the user types anything other than "1"–"5" (like "9" or "abc"), print "Invalid choice. Please select 1-5." and use continue to jump straight back to the menu without asking for numbers.

# 3. Math operations (1–4): Ask for two numbers (num1: float and num2: float) and display the result cleanly.
# 4. Division by zero (choice == "4" and num2 == 0): Guard against crashing with ZeroDivisionError—print "Error: Cannot divide by zero." instead!

# Example Run

# === Simple Calculator ===
# 1. Add | 2. Subtract | 3. Multiply | 4. Divide | 5. Exit
# Choose an option (1-5): 4
# Enter first number: 10
# Enter second number: 0
# Error: Cannot divide by zero.

# Choose an option (1-5): 1
# Enter first number: 12.5
# Enter second number: 7.5
# Result: 12.5 + 7.5 = 20.0

# Choose an option (1-5): 5
# Exiting calculator. Goodbye!

while True:
    choice: str = input(
        "\nEnter your option (1-5):\n"
        "1. Add\n"
        "2. Subtract\n"
        "3. Multiplication\n"
        "4. Division\n"
        "5. Exit\n"
        "-> "
    ).strip()

    if choice == "5":
        print("Exiting calculator. Goodbye!")
        break

    if choice not in ("1", "2", "3", "4"):
        print("Invalid choice! Please select a number between 1 and 5.")
        continue

    first_number: float = float(input("Enter first number: "))
    second_number: float = float(input("Enter second number: "))

    if choice == "1":
        result: float = first_number + second_number
        print(f"Result: {first_number} + {second_number} = {result}")
    elif choice == "2":
        result: float = first_number - second_number
        print(f"Result: {first_number} - {second_number} = {result}")
    elif choice == "3":
        result: float = first_number * second_number
        print(f"Result: {first_number} x {second_number} = {result}")
    elif choice == "4":
        if second_number == 0:
            print("Error: Cannot divide by zero.")
        else:
            result: float = first_number / second_number
            print(f"Result: {first_number} / {second_number} = {result}")
