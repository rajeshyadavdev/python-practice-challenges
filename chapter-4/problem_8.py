# Ask the user for a positive integer number. Determine whether it is an Armstrong Number (also called a narcissistic number)—a number that equals the sum of its own digits each raised to the power of the total number of digits.

# Example Inputs & Outputs

# • Input: 153 (3 digits)
# • Calculation: \(1^3 + 5^3 + 3^3 = 1 + 125 + 27 = \mathbf{153}\)
# • Output: 153 is an Armstrong number.

# • Input: 9474 (4 digits)
# • Calculation: \(9^4 + 4^4 + 7^4 + 4^4 = 6561 + 256 + 2401 + 256 = \mathbf{9474}\)
# • Output: 9474 is an Armstrong number.

# • Input: 123 (3 digits)
# • Calculation: 1³ + 2³ + 3³ = 1 + 8 + 27 = 36 ≠ 123
# • Output: 123 is not an Armstrong number.


num_int: int = int(input("Enter a positive number: "))

if num_int <= 0:
    print("Invalid number. Please enter a positive integer.")
else:
    num_str: str = str(num_int)
    length: int = len(num_str)
    sum_of_digit: int = 0

    for digit in num_str:
        sum_of_digit += int(digit) ** length

    if sum_of_digit == num_int:
        print(f"{num_int} is an Armstrong number.")
    else:
        print(f"{num_int} is not an Armstrong number.")
