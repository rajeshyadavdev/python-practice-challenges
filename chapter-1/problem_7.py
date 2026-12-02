# Ask for the total price of the bill, then ask how many diners there are.
# Divide the total bill by the number of diners and show how much each person must pay.


total_bill: float = float(input("What is the total price of the bill?  "))
num_diners: int = int(input("How many diners are there?  "))
amount_per_person: float = total_bill / num_diners
print(f"Each person must pay: ${amount_per_person:.2f}")


# OUTPUT:
# What is the total price of the bill?  2000
# How many diners are there?  10
# Each person must pay: $200.00
