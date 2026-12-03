"""
Chapter 4: Introduction to `for` Loops in Python
------------------------------------------------
A `for` loop iterates over a sequence (like a range of numbers, a string,
or a list) and executes a block of code once for each item.
"""

# ==========================================
# 1. BASIC SYNTAX WITH range()
# ==========================================
# range(stop) -> starts at 0, stops BEFORE `stop`
print("--- 1. range(5) ---")
for i in range(5):
    print(i, end=" ")  # Output: 0 1 2 3 4
print("\n")

# range(start, stop) -> starts at `start`, stops BEFORE `stop`
print("--- 2. range(1, 6) ---")
for num in range(1, 6):
    print(num, end=" ")  # Output: 1 2 3 4 5
print("\n")

# range(start, stop, step) -> jumps by `step` (can be negative to count backward)
print("--- 3. range(10, 0, -2) ---")
for num in range(10, 0, -2):
    print(num, end=" ")  # Output: 10 8 6 4 2
print("\n")


# ==========================================
# 2. LOOPING THROUGH A STRING
# ==========================================
# Strings are sequences of characters, so `for` grabs one character at a time.
print("--- 4. Looping over a String ---")
word: str = "Python"
for char in word:
    print(char)


# ==========================================
# 3. THE ACCUMULATOR PATTERN (Sum / Count)
# ==========================================
# Create a variable BEFORE the loop to collect totals as the loop runs.
print("\n--- 5. Accumulator Pattern (Sum 1 to 5) ---")
total: int = 0
for n in range(1, 6):
    total += n  # Same as: total = total + n

print(f"Total sum: {total}")  # Output: Total sum: 15


# ==========================================
# 4. LOOP CONTROL: `break` AND `continue`
# ==========================================
print("\n--- 6. break vs continue ---")
for n in range(1, 8):
    if n == 3:
        continue  # Skip 3 and jump to the next iteration
    if n == 6:
        break  # Exit the loop completely when n reaches 6
    print(n, end=" ")  # Output: 1 2 4 5
print("\n")


# ==========================================
# 5. `for-else` BLOCK (Unique to Python!)
# ==========================================
# The `else` block runs ONLY if the loop finishes normally WITHOUT hitting `break`.
print("--- 7. for-else Example ---")
for n in range(1, 5):
    if n == 10:
        break
else:
    print("Loop finished cleanly without breaking!")


# ==========================================
# 6. NESTED `for` LOOPS (Loop inside a Loop)
# ==========================================
# For every 1 step of the outer loop, the inner loop runs completely.
print("\n--- 8. Nested Loop (3x3 Grid) ---")
for row in range(1, 4):
    for col in range(1, 4):
        print(f"({row},{col})", end=" ")
    print()  # Moves to a new line after each row finishes
