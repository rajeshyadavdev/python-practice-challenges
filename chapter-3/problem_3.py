# • Ask the user for an email address (e.g., "rajesh.dev@gmail.com"). Verify that it contains "@" and ends with ".com" or ".in". If valid, extract and print the Username (rajesh.dev) and Domain (gmail.com) separately. If not, print "Invalid Email".

# • Key Methods: .find() or .split("@"), .endswith()

email: str = input("Enter your email: ").strip().lower()

if email.count("@") == 1 and email.endswith((".com", ".in")):
    username, domain = email.split("@")

    # Ensure username isn't empty and domain has characters before .com/.in
    if username and len(domain) > 4:
        print(f"Username: {username}")
        print(f"Domain: {domain}")
    else:
        print("Invalid Email")
else:
    print("Invalid Email")
