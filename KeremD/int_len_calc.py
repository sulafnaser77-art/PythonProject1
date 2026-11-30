num=int(input("enter a number"))
cntr=0
while num>0:
    num1=num%10
    cntr+=1
    num=num//10
print(cntr)

print("-----------------")

number="55555"
number_1=input("enter a number1")
len_number= len(number)
len_number_1=len(number_1)
print(len_number)
print(len_number_1)

print("----------------------------------------------")
num_1 = input ("please define int number")
if num_1.count("-")>0:
    print ("Negative number found")
    num_2 = num_1.replace("-","")
    len = len(num_2)


else:
    num_as_str = str(num_1)
    len = len(num_as_str)
print (len)

print("-----------------------------")



