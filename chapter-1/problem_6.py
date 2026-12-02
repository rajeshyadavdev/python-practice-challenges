"""
Ask how many slices
of pizza the user
started with and ask
how many slices
they have eaten.
Work out how many
slices they have left
and display the
answer in a user-
friendly format.
"""

pizza_slices: int = int(input("How many slices of pizza did you start with? "))
slices_eaten: int = int(input("How many slices have you eaten? "))
slices_left: int = pizza_slices - slices_eaten
print(f"You have {slices_left} slices of pizza left.")

# OUTPUT:
# How many slices of pizza did you start with? 8
# How many slices have you eaten? 3
# You have 5 slices of pizza left.
