#operation you can perform on a list

lst = [i for i in range(1,11)] #Ceates a list with numbers from 1 to 10
lis = [1,2,3,4,5,6,7,8,9,10]
lis.append(10)#adds 10 at the end of the list
print(lis)
lis.remove(2)#removes only the first 2 from the nearest index
print(lis)
lis.pop(0)#removes the number on the index 0
print(lis)
list_copy = lis.copy()#return a copy of the given list
print(list_copy)
list_copy.clear()#clears the list off completly
print(list_copy)
lis.sort(reverse=True)#sort the list from largest to smallest
print(lis)
lis.sort()#sort the list from smallest to largest
print(lis)
lis.reverse()#reverse the list
print(lis)
lis.extend(('rohan','manish'))#it itrates over the string , list , tuple, dict and extends the list with the itrable
print(lis)
lis.insert(0,11)#insert the number onto the given index
print(lis)
print(lis.index("manish"))#Gives the  index of first occerence of the object
print(lis.count("rohan"))#counts the occerence of the object




#
# def fibonacci(number):
#     first = 0
#     second = 1
#     if number == 1:
#         yield f"1'term is {first}"
#
#     elif number == 2:
#         yield f"1' term is {first}"
#         yield f"2' term is {second}"
#
#     else:
#         yield f" 1'th term is {first}"
#         yield f" 2'th term is {second}"
#         for i in range(3 , number):
#             first , second = second , first+second
#             yield f" {i}'th term is {second}"
#
# # try:
# lis = []
# fib = fibonacci(1000)
# try:
#     for i in range(1000000):
#         next(fib)
#
#         lis.append((next(fib)))
# except StopIteration:
#     pass
# for i in lis: print(i)
#
#
#
#  x = 100
#  list1 = [ i for i in range(x) if i in fibonacci(x)]









