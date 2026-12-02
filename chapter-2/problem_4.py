# Ask the user to enter their favourite colour.
# If they enter “red”, “RED” or “Red” display the message “I like red too”,
# otherwise display the message “I don’t like [colour], I prefer red”


colour: str = input("Enter your favourite colour: ").strip()

if colour == "red" or colour == "RED" or colour == "Red":
    print(f"I like {colour.lower()} too!")
else:
    print(f"I don’t like {colour.lower()}, I prefer red")

# Enter your favourite colour: RED
# I like red too!

# Enter your favourite colour: BLUE
# I don’t like blue, I prefer red
