# Ask the user for a year (e.g., 2024, 1900, 2000) and print whether it is a Leap Year or Not a Leap Year.
# RULE:
# • A year is a leap year if it is divisible by 4.
# • Exception: If it is divisible by 100, it is not a leap year...
# • Unless: It is also divisible by 400, in which case it is a leap year.


year: int = int(input("Enter a year: "))

if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
    print(f"{year} is Leap year.")
else:
    print(f"{year} is not leap year.")

# • 2024 → Leap year (normal leap year)
# • 2023 → Not a leap year (normal non-leap year)
# • 1900 → Not a leap year (century trap)
# • 2000 → Leap year (400-year exception)


# Enter a year: 2024
# 2024 is Leap year.

# Enter a year: 2023
# 2023 is not leap year.
