item = input().split(", ")
new_item = input()
bought = input()

item.append(new_item)
if bought in item:
    item.remove(bought)
else:
    print(bought, "tidak ada di daftar")

print("Daftar belanja :", item)
print("Jumlah barang :", len(item))