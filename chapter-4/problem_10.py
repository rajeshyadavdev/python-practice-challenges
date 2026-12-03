# Ask the user for a password and loop through its characters to count how many uppercase letters, lowercase letters, digits, and special symbols (anything that is neither a letter, digit, nor space) it contains.
# Then award 1 point for each of these 5 rules met:
# 1. Length is at least 8 characters (len(password) >= 8)
# 2. Contains at least 1 uppercase letter (upper_count > 0)
# 3. Contains at least 1 lowercase letter (lower_count > 0)
# 4. Contains at least 1 digit (digit_count > 0)

password: str = input("Enter a password to evaluate: ")

if " " in password:
    print("Invalid password: spaces are not allowed.")
else:
    upper_count: int = 0
    lower_count: int = 0
    digit_count: int = 0
    symbol_count: int = 0

    for char in password:
        if char.isupper():
            upper_count += 1
        elif char.islower():
            lower_count += 1
        elif char.isdigit():
            digit_count += 1
        else:
            symbol_count += 1

    score: int = 0
    if len(password) >= 8:
        score += 1
    if upper_count >= 1:
        score += 1
    if lower_count >= 1:
        score += 1
    if digit_count >= 1:
        score += 1
    if symbol_count >= 1:
        score += 1

    if score <= 2:
        strength: str = "Weak"
    elif score <= 4:
        strength: str = "Medium"
    else:
        strength: str = "Strong"

    print(
        f"Uppercase: {upper_count} | Lowercase: {lower_count} | Digits: {digit_count} | Symbols: {symbol_count}"
    )
    print(f"Score: {score}/5 — Strength: {strength}")
