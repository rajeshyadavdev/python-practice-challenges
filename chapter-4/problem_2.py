# Ask the user for a positive integer n. Using a single for loop from 1 to n (inclusive), calculate and print both:
# • Sum of Squares: \(1^2 + 2^2 + \dots + n^2\)
# • Sum of Cubes: \(1^3 + 2^3 + \dots + n^3\)


number: int = int(input("Enter positive integer: "))

if number <= 0:
    print("Invalide input.")
else:
    sum_of_square = 0
    sum_of_cube = 0
    for n in range(1, number + 1):
        sum_of_square += n**2
        sum_of_cube += n**3
    print(f"Sum of squares from 1 to {number}: {sum_of_square}")
    print(f"Sum of cube from 1 to {number}: {sum_of_cube}")
