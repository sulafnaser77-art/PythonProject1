from KeremD.string_example import index

age=int(input("Enter your age:"))
if age>=0 and age<18:
    print("Acording to your age you are an Child")
elif age>=18 and age<65:
    print("you are an Adult")
else:
 print("Senior")


email=input("Enter your email:")
if "@" and "." in email:
    index=email.index("@")
    index_2=email.index(".")
    if index > index_2:
        print("The email is legal")
    else:
        print("the email is not legal")
else:
    print("The email is not legal")