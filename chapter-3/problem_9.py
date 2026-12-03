# • Ask the user for a sentence like "Python is fun to learn".
# • Part A: Reverse the order of the words → "learn to fun is Python"
# • Part B: Keep word order the same, but reverse each individual word → "nohtyP si nuf ot nrael"

# • Key Methods: .split(), .join(), slicing [::-1]

sentence: str = input("Enter your sentence: ").strip()

part_a: str = " ".join(sentence.split()[::-1])
part_b: str = " ".join(sentence[::-1].split()[::-1])
print(part_a)
print(part_b)
