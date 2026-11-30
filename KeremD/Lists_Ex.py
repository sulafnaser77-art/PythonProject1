cities=["Lod","Haifa","Jerusalem","London","Rome"]
max_len=0
for i in cities:
    if len(i) > max_len:
      max_len=len(i)
      max_city=i
print(max_city)

print("---------------------------------------------")

number_list=[77,94,98,87,80]
sum=0
cntr=0
for i in number_list:
    sum+=i
    cntr+=1
print(sum/cntr)

print("----------------------------------------------")

number_list1=[7,8,9,2,4,5]
total=1
for i in number_list1:
    if i==0:
        break
    total*=i
print(total)


