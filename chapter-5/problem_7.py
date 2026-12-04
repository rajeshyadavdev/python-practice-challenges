# Generate a secret random number between 1 and 50 (inclusive) using random.randint(1, 50). Give the user up to 7 attempts to guess the number inside a while loop:
# • If the guess is out of bounds (< 1 or > 50), warn "Out of range! Guess between 1 and 50." and use continue (don't waste one of their 7 attempts!).
# • If the guess equals the secret number, print "You win in X attempt(s)!" and immediately exit with break.
# • If the guess is smaller than the secret number, print "Too low! Try higher."
# • If the guess is larger than the secret number, print "Too high! Try lower."
# • If they run out of all 7 attempts without guessing correctly, use while-else to print "Game Over! The secret number was X."


import random

secret_number: int = random.randint(1, 50)
max_attempts: int = 7
attempts: int = 0

print("I'm thinking of a number between 1 and 50. You have 7 attempts!")

while attempts < max_attempts:
    guess: int = int(
        input(f"Attempt {attempts + 1}/{max_attempts} - Enter your guess: ")
    )

    if guess < 1 or guess > 50:
        print("Out of range! Please enter a number between 1 and 50.")
        continue

    attempts += 1

    if secret_number == guess:
        print(f"You win in {attempts} attempt(s)!")
        break
    elif secret_number > guess:
        print("Too low! Try higher.")
    else:
        print("Too high! Try smaller.")
else:
    print(f"Game Over! The secret number was {secret_number}.")
