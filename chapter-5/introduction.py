"""
Chapter 5: Introduction to `while` Loops in Python
--------------------------------------------------
A `while` loop repeats a block of code as long as a condition stays True.
Use `while` when you don't know upfront how many times the loop will run.
"""

# ==========================================
# 1. BASIC COUNTER (Initialize -> Condition -> Update)
# ==========================================
print("--- 1. Basic Counter (1 to 5) ---")
count: int = 1
while count <= 5:
    print(count, end=" ")
    count += 1  # Crucial: without this, you get an infinite loop!
print("\n")


# ==========================================
# 2. SENTINEL LOOP (Run until user types 'quit')
# ==========================================
print("--- 2. Sentinel Loop (Simulated) ---")
command: str = ""
# Example pattern:
# while command.lower() != "quit":
#     command = input("Enter command (or 'quit' to stop): ")


# ==========================================
# 3. `while True` WITH `break` (Menus & Retries)
# ==========================================
print("--- 3. while True with break ---")
attempts: int = 0
while True:
    attempts += 1
    print(f"Attempt #{attempts}")
    if attempts == 3:
        print("Max attempts reached, breaking out!")
        break
print()


# ==========================================
# 4. `continue` IN A `while` LOOP (Watch Out!)
# ==========================================
# Always update your counter BEFORE `continue`, or it will loop forever!
print("--- 4. continue in while Loop (Skip 3) ---")
num: int = 0
while num < 5:
    num += 1
    if num == 3:
        continue
    print(num, end=" ")  # Output: 1 2 4 5
print("\n")


# ==========================================
# 5. `while-else` BLOCK
# ==========================================
# Runs ONLY if the `while` condition naturally becomes False (no `break`).
print("--- 5. while-else Example ---")
n: int = 3
while n > 0:
    print(n, end=" ")
    n -= 1
    break
else:
    print("-> Liftoff!")
