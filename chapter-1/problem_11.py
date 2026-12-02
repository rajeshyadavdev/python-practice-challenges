"""
Task the user to enter a number over 100 and then enter a number under
10 and tell them how many times the smaller number goes into the larger
number in a user-friendly format.
"""

large_number: int = int(input("Enter a number over 100: "))

small_number: int = int(input("Enter a number under 10: "))

times: int = large_number // small_number
print(f"The smaller number goes into the larger number {times} times.")

# OUTPUT:
# Enter a number over 100: 120
# Enter a number under 10: 12
# The smaller number goes into the larger number 10 times.
