# • Ask the user to create a password and check if it meets all these rules:
# • At least 8 characters long
# • Contains no spaces
# • Is not all letters and not all digits (must have a mix—hint: check not password.isalpha() and not password.isdigit())
# • Is not all lowercase and not all uppercase (must have both upper and lower case)


# • Key Methods: len(), .isalpha(), .isdigit(), .islower(), .isupper()


password: str = input("Enter your password: ")

if (
    len(password) < 8
    or " " in password
    or password.isdigit()
    or password.isalpha()
    or password.islower()
    or password.isupper()
):
    print("Invalide password")
else:
    print("Strong password accepted!")
