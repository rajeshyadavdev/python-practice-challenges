# if-else statement
"""
if condition:
    # code to execute if condition is True
    pass
else:
    # code to execute if condition is False
    pass

"""

# elif statement
"""
if condition1:
    # code to execute if condition1 is True
    pass
elif condition2:
    # code to execute if condition2 is True  
    pass 
else:
    # code to execute if both condition1 and condition2 are False
    pass
    
"""
"""
Comparison Operators
--------------------
Operator  Description 
==        Equal to 
!=        Not equal to 
>         Greater than
<         Less than
>=        Greater than or equal to
<=        Less than or equal to

Logical Operators
------------------
Operator  Description
and       Returns True if both statements are true
or        Returns True if one of the statements is true
not       Returns True if the statement is false

"""

# Example 1
""" 
num:int = int(input("Enter a number:  "))
if num > 10:
    print("This is over 10")
else:
    print("This is not over 10")


If num1 is over 10, it will display the message “This is
over 10”, otherwise it will display the message “This is
under 10”
"""

# Example 2
""" 
num:int = int(input("Enter a number: "))
if num > 10:
    print(“This is over 10”)
elif num == 10:
    print(“This is equal to 10”)
else:
    print(“This is under 10”)



If num1 is over 10, it will display the message “This is over 10”, 
otherwise it will check the next condition. If
num1 is equal to 10, it will display the message “This is
equal to 10”. Otherwise, if neither of the first two
conditions have been met, it will display the message “This is under 10”.
"""

# Example 3
"""

if num >= 10:
    if num <= 20:
        print(“This is between 10 and 20”)
    else:
        print(“This is over 20”)
else:
    print(“This is under 10”)


If num1 is 10 or more then it will test another if statement to see if num1 is less than or
equal to 20. If it is, it will display the message “This is between 10 and 20”. If num1 is not
less than or equal to 20 then it will display the message “This is over 20”. If num1 is not
over 10, it will display the message “This is under 10”
"""

# NOTE:text = str.lower(text)  -->Changes the text to lower case. As Python is case sensitive, this changes the data input by the user into lower case so it is easier to check.

# Example 4
""" 
num = int(input(“Enter a number between 10 and 20: ”))
if num >= 10 and num <= 20:
    print(“Thank you”)
else:
    print(“Out of range”)
    
    
This uses and to test multiple conditions in the if statement. Both the conditions must
be met to produce the output “Thank you”
"""

# Example 5
""" 
num = int(input(“Enter an EVEN number between 1 and 5: ”))
if num == 2 or num == 4:
    print(“Thank you”)
else:
    print(“Incorrect”)

This uses or to test the conditions in the if statement. Just one condition must be met
to display the output “Thank you”.
"""

# answer = num1 == num2 --> Compares num1 and num2 and stores the answer in a variable called answer. The answer will be True if they are equal and False if they are not equal.

# answer = num1 != num2 --> Compares num1 and num2 and stores the answer in a variable called answer. The answer will be True if they are not equal and False if they are equal.

# answer = num1 > num2 --> Compares num1 and num2 and stores the answer in a variable called answer. The answer will be True if num1 is greater than num2 and False if it is not.

# answer = num1 < num2 --> Compares num1 and num2 and stores the answer in a variable called answer. The answer will be True if num1 is less than num2 and False if it is not.

# answer = num1 >= num2 --> Compares num1 and num2 and stores the answer in a variable called answer. The answer will be True if num1 is greater than or equal to num2 and False if it is not.

# answer = num1 <= num2 --> Compares num1 and num2 and stores the answer in a variable called answer. The answer will be True if num1 is less than or equal to num2 and False if it is not.

# answer = num1 and num2 --> Compares num1 and num2 and stores the answer in a variable called answer. The answer will be True if both num1 and num2 are True and False if either one is False.

# answer = num1 or num2 --> Compares num1 and num2 and stores the answer in a variable called answer. The answer will be True if either num1 or num2 is True and False if both are False.

# answer = not num1 --> Compares num1 and stores the answer in a variable called answer. The answer will be True if num1 is False and False if num1 is True.
