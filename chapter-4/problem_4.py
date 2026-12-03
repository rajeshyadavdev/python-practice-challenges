# Ask the user for a word or sentence (e.g., "Python" or "Hello World"). Reverse the string character by character using a for loop, without using slicing ([::-1]) or reversed().

# Example Input & Output
# • Input: "Python"
# • Output: "nohtyP"

name: str = input("Enter your name: ")
reverse_name: str = ""

for char in name:
    reverse_name = char + reverse_name

print(f"Reversed: {reverse_name}")
    