# Ask the user to enter three numbers. 
# Add together the first two numbers and then multiply this total by the third. 
# Display the answer as The answer is [answer].


num1: int = int(input("Enter the first number: "))
num2: int = int(input("Enter the second number: "))
num3: int = int(input("Enter the third number: "))
total: int = (num1 + num2) * num3
print(f"The answer is {total}")

# OUTPUT:
# Enter the first number: 10
# Enter the second number: 12
# Enter the third number: 2
# The answer is 44
