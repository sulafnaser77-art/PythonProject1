
full_name="Leo Messi"
index=full_name.index(" ")
first_name=full_name[0:index]
full_name_lenght=len(full_name)
last_name=full_name[index+1:full_name_lenght]
last_name1=full_name[index+1:]#auto set to string length
last_name_a=full_name[0:-3]#slicing VS the length of the string
is_lower=full_name.islower()
print(is_lower)
print("test end")
print(f"{first_name} {full_name_lenght} {last_name_a} ")