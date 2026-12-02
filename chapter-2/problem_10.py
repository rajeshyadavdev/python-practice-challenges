# Ask the user for three side lengths (a, b, c).
# First check if they can form a valid triangle.
# If valid, classify it as Equilateral, Isosceles, or Scalene. If not, print Invalid Triangle.


side_a: int = int(input("Enter side a of triangle: "))
side_b: int = int(input("Enter side b of triangle: "))
side_c: int = int(input("Enter side c of triangle: "))

if side_a <= 0 or side_b <= 0 or side_c <= 0:
    print("Sides must be positive.")
elif side_a + side_b > side_c and side_b + side_c > side_a and side_c + side_a > side_b:
    if side_a == side_b == side_c:
        print("Equilateral")
    elif side_a == side_b or side_b == side_c or side_a == side_c:
        print("Isosceles")
    else:
        print("Scalene")
else:
    print("Invalid Triangle")


# • Rules:
# • Valid Triangle:
# The sum of any two sides must be strictly greater than the third side (a + b > c, a + c > b, and b + c > a), and all sides must be > 0.
# • Equilateral: All 3 sides are equal.
# • Isosceles: Exactly 2 sides are equal.
# • Scalene: All 3 sides are different.


# • 5, 5, 5 → Equilateral
# • 5, 5, 8 → Isosceles
# • 3, 4, 5 → Scalene
# • 2, 2, 10 → Invalid Triangle (catches the fake isosceles trap!)
# • 0, 4, 5 → Sides must be positive.
