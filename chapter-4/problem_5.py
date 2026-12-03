# Ask the user for any mixed text containing letters, spaces, symbols, and numbers (e.g., "Order #452 costs ₹190"). Loop through every character in the string, check if it is a digit, and add its numeric value to a running total.

# Example Input & Output

# • Input: "Order #452 costs ₹190"
# • Digits found: 4, 5, 2, 1, 9, 0
# • Output: Sum of digits: 21

text: str = input(
    "Enter any text mixed with letters, spaces, symbols, and numbers: "
).strip()

sum_of_digit: int = 0

for n in text:
    if n.isdigit():
        sum_of_digit += int(n)

print(f"Sum of digits: {sum_of_digit}")
