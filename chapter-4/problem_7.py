# Ask the user for an integer n and determine whether it is a Prime Number (a number greater than 1 that has no positive divisors other than 1 and itself).

# Example Inputs & Outputs

# • Input: 1 or 0 or -5 → Output: Not a prime number (Edge case: numbers <= 1 are never prime!)
# • Input: 2 → Output: 2 is a prime number (The smallest and only even prime!)
# • Input: 29 → Output: 29 is a prime number
# • Input: 36 → Output: 36 is not a prime number

number: int = int(input("Enter an integer: "))

if number <= 1:
    print(f"{number} is not a prime number.")
else:
    # Check from 2 up to int(number ** 0.5) inclusive
    for i in range(2, int(number**0.5) + 1):
        # If `number` is divisible by `i`, print not prime and `break`!
        if number % i == 0:
            print(f"{number} is not a prime number.")
            break
    else:
        print(f"{number} is a prime number.")
