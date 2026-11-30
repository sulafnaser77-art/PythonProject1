num_2=input("please define a number")
if "." in num_2:
    index=num_2.index(".")
    num_new=num_2[:index]
    print(len(num_new))
else:
    print("this is not a float number")


num_1=input("enter a number:")
index=num_1.index("0")
if index==0:
    num_3=num_1[index+1:]
    print(len(num_3))
else:
    print("this number dont have a zero in the beging of the number")






