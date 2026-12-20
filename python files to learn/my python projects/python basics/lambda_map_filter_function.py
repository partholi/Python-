# print("hi this is if 'if' statement is ture") if False else print("hi is if the second if  is true") if False else print("i am true")

def cube(number):print(number*number*number)

# print(cube(2))

#lambda function is an anonemous function. you don't need to make using def.
print((lambda x : x*x*x)(2))# this is the lambda function that only took one line to do the same work.

for i in range(1,10):print((lambda x: x**2)(i)) #for loop using lambda function


lis = [1,2,3,4,5,6,7]
l = [1,2,3,4,5,6,7]


# this is the list
#  map function returns in map type so you have to covert to your desired type.
cube = list(map(lambda x: x**3 , lis))
print(cube)
print(list(map(lambda x,y : x+y , l,lis)))


# whan a function takes a function as an argument its called as a higher order function ex map, filter, reduce.

# filter is same like the map but it filters the object as per the function
# filter returns filter type so you have to covert it as you desire
less_then_two = list(filter(lambda x : x>4 , lis))
print(less_then_two)


from functools import reduce
# reduce function needs to be inported
# reduce function itraters over 2 vreables

list_1 = [1,2,3,4,5,6]
red = reduce(lambda x ,y: x+y , list_1 )
print(red)


