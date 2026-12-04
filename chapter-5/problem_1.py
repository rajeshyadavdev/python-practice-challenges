# Ask the user for a positive integer num (e.g., 12345). Reverse the digits using pure math inside a while num > 0: loop—without converting num to a string!

# How the Two Math Operators Work (% 10 and // 10)

# • num % 10 grabs the last digit (12345 % 10 → 5).
# • num // 10 chops off the last digit (12345 // 10 → 1234).
# • reversed_num = (reversed_num * 10) + last_digit shifts your existing reversed digits left and tacks the new digit onto the end!"

number: int = int(input("Enter a positive number: "))

if number < 0:
    print("Invalid input. Please enter a positive integer.")
else:
    reversed_num: int = 0
    temp: int = number

    while temp > 0:
        last_digit: int = temp % 10
        reversed_num = (reversed_num * 10) + last_digit  # if number is 123, the 3,2,1
        temp //= 10  # Shorthand for: temp = temp // 10    12,1,0

    print(f"Reversed number: {reversed_num}")


# check is palindrome

if number == reversed_num:
    print(f"{number} is Palindromes number.")
else:
    print(f"{number} is not Palindromes number.")
