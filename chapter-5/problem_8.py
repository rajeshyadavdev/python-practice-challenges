# Ask the user for a binary number as an integer (e.g., 1011). Using a while loop and pure math (% 10, // 10, and powers of 2), convert it into its decimal equivalent (11)—without using Python's built-in int("1011", 2)!

# Example Inputs & Outputs

# • Input: 1011
# • Calculation: \((1 \times 2^3) + (0 \times 2^2) + (1 \times 2^1) + (1 \times 2^0) = 8 + 0 + 2 + 1 = \mathbf{11}\)
# • Output: Decimal equivalent: 11
# • Input: 10000 → Output: Decimal equivalent: 16
# • Input: 1021 → Output: Invalid binary number! Digits must only be 0 or 1. (Interview Edge Case!)


binary: int = int(input("Enter a binary number (only 0s and 1s): "))

if binary < 0:
    print("Invalid input: please enter a non-negative binary number.")
else:
    decimal: int = 0
    power: int = 0
    temp: int = binary

    while temp > 0:
        last_digit: int = temp % 10

        if last_digit not in (0, 1):
            print("Invalid binary number! Digits must only be 0 or 1.")
            break

        decimal += last_digit * (2**power)
        power += 1
        temp //= 10
    else:
        print(f"Decimal equivalent of {binary} is: {decimal}")
