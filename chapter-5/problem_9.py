# Ask the user for a positive integer number. Determine whether it is a Strong Number—a number whose digits' factorials add up to the original number itself.

# Example Inputs & Outputs

# • Input: 145
# • Calculation: \(1! + 4! + 5! = 1 + 24 + 120 = \mathbf{145}\)
# • Output: 145 is a Strong Number!
# • Input: 2
# • Calculation: \(2! = \mathbf{2}\)
# • Output: 2 is a Strong Number! (Fun fact: Only 4 Strong numbers exist in base 10: 1, 2, 145, and 40585!)


number: int = int(input("Enter a positive integer: "))

if number <= 0:
    print("Invalid input: please enter a positive integer.")
else:
    total_factorial_sum: int = 0
    temp: int = number

    while temp > 0:
        last_digit: int = temp % 10

        # Inner loop: compute factorial of `last_digit`
        fact: int = 1
        for i in range(1, last_digit + 1):
            fact *= i

        total_factorial_sum += fact
        temp //= 10

    if total_factorial_sum == number:
        print(f"{number} is a Strong Number!")
    else:
        print(f"{number} is not a Strong Number.")
