item_count = int(input())

stock = {}

for i in range(item_count):
	data = input().split()

	item_name = data[0]
	quantity = int(data[1])

	stock[item_name] = quantity

sale_count = int(input())

for i in range(sale_count):
	data = input().split()

	item_name = data[0]
	sold = int(data[1])

	if item_name in stock:
		if stock[item_name] >= sold:
			stock[item_name] -= sold
			print("Terjual", item_name, sold, ", sisa", stock[item_name])
		else:
			print("Stok", item_name, "tidak cukup")
	else:
		print("Barang", item_name, "tidak ada")

print("Stok akhir :", stock)