# Factorial of a Number
# Write a program to find the factorial of a number using a loop.

# Reverse a String
# Input a string and print it in reverse order.

# Fibonacci Sequence
# Print the first n terms of the Fibonacci sequence.

# Count Vowels in a String
# Write a function that counts the number of vowels in a given string.

def factorial(number):
    a = 1
    for i in range(1, number + 1):
        a *= i
    print(f"factorial of number {number} = {a}")

def reversestr(str):
    a = ""
    length = len(str)
    for i in range(0,length):
        a += str[length-i -1]
    print(f"reverse of {str} = {a}")

def fibonacci(number):
    first = 0
    second = 1
    if number == 1:
        print(f"1'term is {first}")

    elif number == 2:
        print(f"1' term is {first}")
        print(f"2' term is {second}")

    else:
        print(f" 1'th term is {first}")
        print(f" 2'th term is {second}")
        for i in range(3 , number):
            first , second = second , first+second
            print(f" {i}'th term is {second}")

def countvowels(str):
    num_of_vowels = 0
    for i in str:
        if i == "a" or i == "e" or i == "i" or i == "o" or i == "u" :
            num_of_vowels += 1
    print(num_of_vowels)


# term = int(input("enter the number of term you want to print : "))
# fibonacci(term)

# string = input("enter the string : ")
# reversestr(string)



# number = int(input("enter the number : "))
# countvowels(string)
# factorial(number)



# intermediate programes
#
# Check for Palindrome
# Determine whether a given string is a palindrome.
#
# Find the Second Largest Number in a List
# Given a list, find the second largest element.
#
# Count Frequency of Characters in a String
# Use a dictionary to count the frequency of each character.
#
# Remove Duplicates from a List
# Write a function to remove duplicate values from a list.
#
# Sort a List of Tuples by Second Element
# Sort a list of tuples (name, score) by score.
#
# Read and Write to a File
# Create a text file, write some data, and read it back.
#
# Check for Anagrams
# Determine if two strings are anagrams of each other.
#
# List Comprehension Practice
# Use list comprehensions to create a list of squares of even numbers between 1 and 20.
#
# Use of map(), filter(), and reduce()
# Apply functional programming concepts using these functions.
#
# Create a Class for a Bank Account
# Implement a simple class that simulates basic operations like deposit, withdrawal, and balance inquiry.


def checkpalendrom(str):
    if str == str[::-1]:
        print(f"The string {str} is a palendrom")
    else:
        print(f"The string {str} is not a palendrom")

def secondlargest(list):
    largest = 0
    seclargest = 0
    for i in list:
        if i > largest:
            seclargest = largest
            largest = i
    print(f"The second largest number in {list} is {seclargest}")
    print(f'The largest number in {list} is {largest}')

def countfrequency(str , charecter ):
    list = []
    count = 0
    for i in str:
        list.append(i)

    for i in list:
        if charecter in list:
            list.remove(charecter)
            count += 1
    print(f"The frequency of {charecter} in string '{str}' is {count}")


def removeduplecats(list):
    for i in range(len(list)):
        for j in range(i+1,len(list)):
            if list[i] == list[j]:
                list[j] = None
    for number in list[:]:
        if number is None:
            list.remove(number)
    print(f"The list with no duplicates is {list}")

def sort_tuple(tup):
    copy_tup = ()
    for i in range(len(tup)):
        if i[1] > tup[i+1][1]:
            tup[i] = tup[i+1]







# countfrequency("This is a example string so i can test the function" , "t")

list = [1,3,3,5,6,6,4,3,34,3,4,5,4,45,4,5]
removeduplecats(list)
# secondlargest(list)

# str = input("enter the string : ")
# checkpalendrom(str)





