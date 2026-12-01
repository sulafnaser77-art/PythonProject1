def lastname(name):
  index=name.index(" ")
  new_name=name[index+1:]
  return new_name

def same_lastname(fullname_1,fullname_2):
    return lastname(fullname_1)==lastname(fullname_2)


name_1="Noa Halabi"
name_2= lastname(name_1)
print(name_2)
name_3="Daniel Halabi"
name_4=lastname(name_3)
print(name_4)
name_5=same_lastname(name_1,name_3)
print(name_5)
