# • Ask the user to type a proposed Python variable name (e.g., "2nd_user", "first name", "user_age"). Check if it is a valid identifier using .isidentifier(), and also check that it is all lowercase (PEP 8 style). Print clear feedback explaining why it passed or failed.

# • Key Methods: .isidentifier(), .islower()

import keyword

variable: str = input("Enter your variable name: ").strip()

if not variable.isidentifier() or keyword.iskeyword(variable):
    print("Invalid variable name.")
elif variable.isupper():
    print(f"Valid PEP 8 constant name: {variable}")
elif variable == variable.lower():
    print(f"Valid PEP 8 variable name: {variable}")
else:
    print(
        "Valid syntax, but violates PEP 8 (use snake_case for variables or UPPER_CASE for constants)."
    )
