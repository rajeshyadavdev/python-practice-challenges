# Ask the user for an integer size (e.g., 5) and print a hollow square border made of * using nested for loops.

"""
* * * * *
*       *
*       *
*       *
* * * * *
"""

size: int = int(input("Enter square size: "))

if size < 2:
    print("Invalid size. Please enter a number >= 2.")
else:
    for row in range(size):
        for col in range(size):
            # Check if (row, col) is on any of the 4 borders
            if row == 0 or row == size - 1 or col == 0 or col == size - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()  # Jump to the next line after finishing each row
