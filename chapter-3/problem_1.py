# • Ask the user for their full name (which might have messy extra spaces and random capitalization, like "   rAjEsH    yAdAv  "). Clean the outer spaces, fix the capitalization to Title Case, and print "Welcome, Rajesh Yadav!".

# • Key Methods: .join(),split(),title()

raw_name: str = input("Enter your full name: ")
clean_name: str = " ".join(raw_name.split()).title()
print(f"Welcome, {clean_name}!")

