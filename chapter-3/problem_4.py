# • Ask the user for a word or phrase (e.g., "Madam" or "Race car"). Ignore spaces and letter casing, and check if it reads the exact same forward and backward.

# • Key Methods: .replace(" ", ""), .lower(), and string slicing [::-1]

phrase: str = input("Enter your word or phrase: ").lower().replace(" ", "")

if phrase == phrase[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")

