#This is the simple way of passing argument
def sum(x , y):
    return x+y


#This method is of passing argument is called defalt argument
def multyplay(x = 2 , y = 5):# If no argument is given then the defalt argument is passed
    return x * y


sum(9 , 7)# in the way order matter
sum(y=2 , x=9)# if you pass the argument this way the order does not matter


# In this way of passing argument you can pass any number of argument and the argument will be made in a tuple 
# %%
def average(*numbers): # It creats a tuple called numbers
    sum = 0
    i = 0
    for number in numbers:
        sum += number
        i += 1
    return sum / i

print(average(2,3,4,5,6,7,8,9))


# It takes multipal arguments and converts them into a dictnary to use in the function
def details(**detail):
    print(f"hello {detail["name"]} your are is {detail["age"]} .")



details(name = "rohan",age = 19)

