cities = []

for i in range(5):
    city = input("Enter a city name: ")
    cities.append(city)

longest_city = cities[0]

for city in cities:
    if len(city) > len(longest_city):
        longest_city = city

print("The longest city name is:", longest_city)