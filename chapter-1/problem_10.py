"""
There are 2,204 pounds in a kilogram. Ask the
user to enter a weight in kilograms and convert it
to pounds.
"""

weight_kg: float = float(input("Enter a weight in kilograms: "))
weight_lb: float = weight_kg * 2.204
print(f"{weight_kg} kilograms is equal to {weight_lb:.2f} pounds.")

# OUTPUT:
# Enter a weight in kilograms: 70
# 70.0 kilograms is equal to 154.28 pounds.
