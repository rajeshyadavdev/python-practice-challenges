"""
Ask the user to enter
two numbers. Add
them together and
display the answer as
The total is [answer]
"""

num1: int = int(input("Enter the first number: "))
num2: int = int(input("Enter the second number: "))
total: int = num1 + num2
print(f"The total is {total}")

# OUTPUT:
# Enter the first number: 123
# Enter the second number: 120
# The total is 243
