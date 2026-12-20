x = "rohan"
print(len(x))
print(x[::-1])

list = []

for i in x:
    list.append(i)
print(list)

if "r" in list:
    print("yes")
    list.remove("r")
    print(list)

tup = [("rohan", 99), ("manish", 67)]
for i in range(len(tup)):
    if tup[i][1] > tup[i][1]:
        tup[i] = tup[i + 1]

print(tup)