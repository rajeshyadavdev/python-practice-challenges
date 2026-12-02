"""
Ask for the user’s first name and then ask for
their surname and display the output message
Hello [First Name] [Surname]
"""

first_name: str = input("Enter your first name: ")
surename: str = input("Enter your surname: ")
print(f"Hello {first_name} {surename}")

# OUTPUT
# Enter your first name: Rajesh
# Enter your surname: Yadav
# Hello Rajesh Yadav
