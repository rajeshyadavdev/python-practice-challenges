"""
Ask for two numbers. If
the first one is larger
than the second, display
the second number first
and then the first
number, otherwise show
the first number first and
then the second.
"""

first_number:int = int(input("Enter the first number: "))
second_number:int = int(input("Enter the second number: "))

if first_number > second_number:
    print(second_number,first_number)
else:
    print(first_number,second_number)

  
#Enter the first number: 10
# Enter the second number: 3
#3 10  

  
