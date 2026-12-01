item_count = int(input())

stock = {}

for i in range(item_count):
	data = input().split()

	item_name = data[0]
	quantity = int(data[1])

	stock[item_name] = quantity

for item_name, quantity in stock.items():
	print(item_name, ":", quantity)

search_item = input()

if search_item in stock:
	print("Stok", search_item, "saat ini :", stock[search_item])
else:
	print("Barang", search_item, "tidak ada di gudang")