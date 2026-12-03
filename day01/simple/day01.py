with open("day01.txt", "r") as f:
    number = [int(i) for i in f.read().split("\n")]
    f.close()

most_frequent = {}

for num in number:
    if not most_frequent.get(num): most_frequent[num] = 0
    most_frequent[num] += 1

sort = sorted(most_frequent.items(), key=lambda item: item[1], reverse=True)
print(sort[0][0] * sort[1][0] * sort[2][0])
