# Ask the user for a positive integer n. Repeatedly transform n using a while loop until it reaches 1:
# • If n is even (n % 2 == 0), divide it by 2 using integer division (n //= 2).
# • If n is odd, multiply it by 3 and add 1 (n = 3 * n + 1).

n: int = int(input("Enter a positive integer: "))

if n <= 0:
    print("Invalid input: please enter a positive integer.")
else:
    steps: int = 0
    print(f"Sequence: {n}", end="")

    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1

        steps += 1
        print(f" -> {n}", end="")

    print(f"\nTotal steps: {steps}")
