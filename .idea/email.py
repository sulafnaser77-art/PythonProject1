email = input("Enter your email: ")

if "@" in email and "." in email and " " not in email:
    print("Email is valid")
else:
    print("Email is invalid")