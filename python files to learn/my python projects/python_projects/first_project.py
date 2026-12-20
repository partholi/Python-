import re

def check_balanced(text):
    temp_lis = []
    maching_dict = {')': '(', '}': '{', ']': '[' }

    for char in text:
        if char in "([{":
            temp_lis.append(char)
        elif char in ")]}":
            if not temp_lis or temp_lis[-1] != maching_dict[char]:
                return "the text is not balanced"
            temp_lis.pop()
    return "the text is balanced" if not temp_lis else "not balanced"

def first_missing_int(lis):
    for i in range(1 , 1000000):
        if i not in lis:
            return f"the first positive missing integer is {i} "

def longest_substring(string):
    temp_lis = []
    for char in string:
        if char not in temp_lis:
            temp_lis.append(char)
        else:
            return "".join(temp_lis)
    return "".join(temp_lis)

def fizz_buzz(lis , fizz = "fizz" , buzz = "buzz"):
    for i in lis:
        if i % 3 == 0 and  i % 5 == 0:
            print(f'{fizz}{buzz}')
            continue
        elif i % 5 == 0:
            print(buzz)
        elif i % 3 == 0:
            print(fizz)
        else:
            print(i)
    return 0

def anagrams(str1 , str2):
    count_1 = [str for str in str1]
    count_2 = [str for str in str2]
    count_1.sort()
    count_2.sort()
    if count_1 == count_2:
        print(f"the strings {str1} and {str2} are anagrams")
    else:
        print("the strings are not  anagrams")

def count_freq(str):
    str = str.lower()
    lis = str.split()
    dict = {}
    for word in lis:
        if word not in dict:
            dict[word] = 1
        else:
            dict[word] += 1
    count_freq = 0
    largest_word = ""
    for word in dict:
        if dict[word] > count_freq:
            count_freq = dict[word]
            largest_word = word
    print(count_freq, largest_word)

def flatten(nested_list):
    reverse_list = list(nested_list[::-1])
    flatened_list =[]
    while reverse_list:
        current = reverse_list.pop()
        if isinstance(current , list): # isinstance checks if the first arg is a type of 2 arg
            reverse_list.extend(current[::-1])
        else:
            flatened_list.append(current)
    return flatened_list

def pyramid(n_layers):
    star_count = 0
    for i in range(1 ,n_layers+1):
        print(" " * (n_layers - i) , "*" * (i + star_count)  )
        star_count += 1

def valid_email(email):
    if "@" in email and "." in email:
        if "@" != email[0] and "@" != email[-1]:
            if "." not in email.split("@")[0]:
                return "the email is valid"
    return "the email is not valid"

import random
def unfair_dice():
    probability = {1: 0.1, 2: 0.2, 3: 0.3, 4: 0.2, 5: 0.1, 6: 0.1}
    return random.choices(list(probability.keys()), weights = list(probability.values()) , k = 1)[0]




# for i in range(10):
#     print(unfair_dice())
# print(valid_email("unknownpartholi. @gmailcom"))

# pyramid(9)





# print(flatten([[1,2,3],[4,5,6],[7,8,9]]))




# string = "rohan rohan rohan rohan is a a a  is is is a a "
# count_freq(string)


# str1 = "rohan"
# str2 = "harwon"
# anagrams(str1, str2)

# lis = [1,2,3,4,5,6,7,8,8,9,0,0,98,8,7,7,6,5,5,4]
#
#
# fizz_buzz(lis )
#
#
#
#
#
# strings = "rohan is a worrier"
# print(longest_substring(strings))

# lis = [5,1,2,3,5,5,6,7,8,9,10,11,12,13,14]
# print(first_missing_int(lis))



# text = "({[{{([])}}]})"
# print(check_balanced(text))
