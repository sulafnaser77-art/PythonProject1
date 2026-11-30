cities=["London","Paris","Rome","Lod","New-York","Haifa"]
nums =[23,45,33,55,99,56,0]
for city in cities:
    if "-" in cities:
        continue
    l=len(city)
    print(f"in city {city} there are {l} Char's")

city_second=cities[1]
new_list=cities[1:3]
before_last=cities[-2]
l=len(cities)
cities.append("Tel-Aviv")
cities.insert(0,"Tel_Aviv")
cities.count("lod")
cities.index("Paris")
print(cities)


dic_example={
    "first_name":"Leo",
    "last_name":"Messi",
    "age":44
}
age=dic_example.get("age")
age_1=dic_example.get("age1",33)#Another option to get value from dic
Key=dic_example.keys()
item=dic_example.items()
l_dic= len(dic_example)
dic_example["new_age"]=55#מוסיף למילון ערך שה KEY זה NEWAGE והערך55
print(Key)
print(item)
print(age_1)
print(l_dic)


