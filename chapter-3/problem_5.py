# •  Ask the user for a sentence. Count and display the total number of vowels, consonants, digits, and spaces. (Hint: Use .lower() first and check characters with .isalpha() and .isdigit() so punctuation isn't counted as a consonant!)

# • Key Methods: .lower(), .isalpha(), .isdigit()

sentence: str = input("Enter a sentence: ").lower()

vowels: int = (
    sentence.count("a") + sentence.count("e") + sentence.count("i")
    + sentence.count("o") + sentence.count("u")
)

consonants: int = (
    sentence.count("b") + sentence.count("c") + sentence.count("d") + sentence.count("f")
    + sentence.count("g") + sentence.count("h") + sentence.count("j") + sentence.count("k")
    + sentence.count("l") + sentence.count("m") + sentence.count("n") + sentence.count("p")
    + sentence.count("q") + sentence.count("r") + sentence.count("s") + sentence.count("t")
    + sentence.count("v") + sentence.count("w") + sentence.count("x") + sentence.count("y")
    + sentence.count("z")
)

digits: int = (
    sentence.count("0") + sentence.count("1") + sentence.count("2") + sentence.count("3")
    + sentence.count("4") + sentence.count("5") + sentence.count("6") + sentence.count("7")
    + sentence.count("8") + sentence.count("9")
)

spaces: int = sentence.count(" ")

print(f"Vowels: {vowels}, Consonants: {consonants}, Digits: {digits}, Spaces: {spaces}")




# Enter a sentence: i am a good boy
# Vowels: 6, Consonants: 5, Digits: 0, Spaces: 4


# with for loop it easy very easy
