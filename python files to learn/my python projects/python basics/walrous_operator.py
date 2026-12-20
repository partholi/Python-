#the walrous operator is an operater that lets you asine values to a variable in print statements or in any function

bule = True
# print(bule = False)# this will give error

print(bule := False) #output = False


fruitlis = []
while True:  # this is the normal way to add fruits in a list
    fruit = input("enter a fruit : ")
    if fruit.lower() == "quit":
        break
    fruitlis.append(fruit)
print(fruitlis)

fruits = [] # this is the method using walsous
while (fruit := input("enter a fruit : ")) != "quit":
    fruits.append(fruit)

print(fruits)
