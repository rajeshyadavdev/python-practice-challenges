# Ask the user for two positive integers a and b, and find their Greatest Common Divisor (GCD)—the largest number that divides both a and b cleanly with zero remainder—using a while loop.

# Example Inputs & Outputs

# • Input: a = 48, b = 18 → Output: GCD of 48 and 18 is 6
# • Input: a = 17, b = 5 → Output: GCD of 17 and 5 is 1 (Co-prime numbers)
# • Input: a = 0, b = 25 → Output: GCD of 0 and 25 is 25

# How the Euclidean while Loop Works

# Instead of testing every divisor from 1 up to min(a, b), Euclid's algorithm repeatedly replaces (a, b) with (b, a % b) until the remainder (b) becomes 0:
# Step-by-Step Trace (a = 48, b = 18):
# 1. b (18) is not 0 → remainder 48 % 18 = 12 → now a = 18, b = 12
# 2. b (12) is not 0 → remainder 18 % 12 = 6 → now a = 12, b = 6
# 3. b (6) is not 0 → remainder 12 % 6 = 0 → now a = 6, b = 0
# 4. b is now 0 → loop stops, and a (6) is the GCD!

# Notice: You don't even have to worry if a < b initially—for example, if a = 18, b = 48, the very first step calculates 18 % 48 = 18 and automatically swaps them to a = 48, b = 18!

num1: int = int(input("Enter first positive integer: "))
num2: int = int(input("Enter second positive integer: "))

if num1 < 0 or num2 < 0 or (num1 == 0 and num2 == 0):
    print("Invalid input: please enter non-negative integers (not both zero).")
else:
    a: int = num1
    b: int = num2

    while b != 0:
        a, b = b, a % b

    gcd: int = a
    lcm: int = (num1 * num2) // gcd

    print(f"GCD of {num1} and {num2} is: {gcd}")
    print(f"LCM of {num1} and {num2} is: {lcm}")
