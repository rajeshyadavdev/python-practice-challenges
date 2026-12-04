# Set a secret 4-digit PIN in your code (e.g., CORRECT_PIN: str = "4321"). Give the user up to 3 attempts to enter the right PIN using a while loop:

# • If they enter the matching PIN, print "Access Granted! Welcome." and immediately exit the loop using break.

# • If they enter the wrong PIN, show how many attempts remain (e.g., "Incorrect PIN. 2 attempt(s) left.").

# • If they fail all 3 attempts without entering the right PIN, print "Card Blocked! Too many failed attempts."

PIN: str = "4321"
attempts: int = 3

while attempts > 0:
    user_pin: str = input("Enter your 4-digit PIN: ").strip()

    if user_pin == PIN:
        print("Access Granted! Welcome.")
        break

    attempts -= 1
    print(f"Incorrect PIN. {attempts} attempt(s) left.")
else:
    print("Card Blocked! Too many failed attempts.")


# Enter your 4-digit PIN: 1111
# Incorrect PIN. 2 attempt(s) left.
# Enter your 4-digit PIN: 2222
# Incorrect PIN. 1 attempt(s) left.
# Enter your 4-digit PIN: 3333
# Incorrect PIN. 0 attempt(s) left.
# Card Blocked! Too many failed attempts.
