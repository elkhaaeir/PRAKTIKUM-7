city_count = int(input())

cities = []

for i in range(city_count):
	data = input().split()

	city_name = data[0]
	latitude = float(data[1])
	longitude = float(data[2])

	city = (city_name, latitude, longitude)

	cities.append(city)

for city_name, latitude, longitude in cities:
	print(city_name, ": lintang", latitude, ", bujur", longitude)

print("Tujuan pertama :", cities[0])