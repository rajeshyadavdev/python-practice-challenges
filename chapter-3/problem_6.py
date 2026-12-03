# • Ask the user for a 10-digit mobile number (e.g., "9876543210"). First validate that it is exactly 10 digits long and contains only numbers. If valid, mask the first 6 digits and print "******3210".

# • Key Methods: .strip(), .isdigit(), len(), string slicing [-4:]

mobile_numner:str = input("Enter your 10-digits mobile number: ").strip()


if len(mobile_numner) == 10 and mobile_numner.isdigit() and mobile_numner.startswith(("9","8","7","6")):
    masked_number:str = "*"*6 + mobile_numner[-4:]
    print(f"Masked Number: {masked_number}")
else:
    print("Invalide mobile number, please enter 10-digits mobile number.")  
