# Ask the user for two integers: start and end. Loop through the inclusive range from start to end and print all numbers that are divisible by 3 or 5, excluding any number divisible by both 3 and 5 (i.e., divisible by 15).

# Example Input & Output

# • Input: start = 1, end = 20
# • Output: 3 5 6 9 10 12 18 20 (Notice 15 is skipped!)

start: int = int(input("Enter starting number: "))
end: int = int(input("Enter ending number: "))

if start > end:
    print("Invalid input: start must be less than or equal to end.")
else:
    for n in range(start, end + 1):
        if n % 15 == 0:
            continue
        if n % 3 == 0 or n % 5 == 0:
            print(n, end=" ")
    print()

# OUTPUT:
# Enter starting number: 1
# Enter ending number: 30
# 3 5 6 9 10 12 18 20 21 24 25 27
