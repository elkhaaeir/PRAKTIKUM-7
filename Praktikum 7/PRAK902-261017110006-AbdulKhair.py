scores = []

for x in input().split():
	scores.append(int(x))

scores.sort()

highest = max(scores)
lowest = min(scores)
average = sum(scores) / len(scores)

print("Nilai urut :", scores)
print("Tertinggi :", highest)
print("Terendah :", lowest)
print("Rata-rata : {:.2f}".format(average))