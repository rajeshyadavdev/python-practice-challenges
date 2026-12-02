"""
Ask the user for their name and their age. Add 1 to their age
and display the output [Name] next birthday you
will be [new age].
"""

name: str = input("What is your name? ")
age: int = int(input("What is your age? "))
new_age = age + 1
print(f"{name} next birthday you will be {new_age}")

# OUTPUT:
# What is your name? Rajesh
# What is your age? 31
# Rajesh next birthday you will be 32
