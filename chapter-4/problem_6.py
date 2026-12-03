# Ask the user for a word (e.g., "swiss" or "aabbcc"). Loop through each character from left to right and find the first character that appears only once in the entire word.

# • As soon as you find it, print it and immediately stop the loop using break.
# • If no unique character exists (every character repeats), print "No unique character found"

word: str = input("Enter a word: ").strip().lower()

for char in word:
    if word.count(char) == 1:
        print(f"First non-repeating character: {char}")
        break
else:
    print("No unique character found")
