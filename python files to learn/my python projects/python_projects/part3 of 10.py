def smart_vowel_counter(string):
    i = 0
    count = 0
    for char in string:
        if i != 0:
            if char in "aeiou" and string[i - 1] != "q":
                count += 1
        i += 1
    return count

def coded(string):
    copy_string = []
    for char in string:
        if 65 <= ord(char) <= 90:
            if ord(char) > 87:
                copy_string.append(chr(ord(char) - 23))
                continue
            copy_string.append(chr(ord(char) + 3))
        elif 97 <= ord(char) <= 122:
            if ord(char) > 119:
                copy_string.append(chr(ord(char) - 23))
                continue
            copy_string.append(chr(ord(char) + 3))
        else:
            copy_string.append(char)
    return "".join(copy_string)

def trend_counter(temperature):
    i = 0
    trend = 0
    for temp in temperature:
        if temp == '':
            continue
        if temp < temperature[i + 1]:
            trend += 1
            i += 1
        if i >= len(temperature) - 1:
            break
    return trend

def recipt_calculator(recipt):
    recipt = recipt.split(',')
    total_amount = 0.0
    alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#%^&*();,/?|{}[]_="
    for entry in recipt:
        if ":" not in entry:
            continue
        is_valid = True
        for char in alphabet:
            if char in entry.split(":")[1]:
                is_valid = False
        if is_valid:
            if entry.split(":")[1] == '' or entry.split(":")[1] == ' ':
                continue
            elif entry.split(":")[1][0]  == "$" or entry.split(":")[1][0] == "+":
                total_amount += float(entry.split(":")[1][1:])
                continue
            elif entry.split(":")[1][0] == "-":
                total_amount -= float(entry.split(":")[1][1:])
                continue
            elif entry.split(":")[1] == " ":
                continue
            total_amount += float(entry.split(":")[1])
    return total_amount

def pluralize(word):
    irregular_plurals = {
        "child": "children",
        "mouse": "mice",
        "person": "people",
        "foot": "feet",
        "tooth": "teeth",
        "goose": "geese",
        "man": "men",
        "woman": "women",
        "ox": "oxen",
        "fish": "fish",
        "sheep": "sheep",
        "deer": "deer"
    }
    if word.lower() in irregular_plurals:
        return irregular_plurals[word.lower()]
    if word.endswith('y') and not word[-2] in ['a', 'e', 'i', 'o', 'u']:
        return word[:-1] + 'ies'
    if word.endswith(('s', 'x', 'z', 'ch', 'sh')):
        return word + 'es'
    if word.endswith('f'):
        return word[:-1] + 'ves'
    if word.endswith('fe'):
        return word[:-2] + 'ves'
    if word.endswith('o'):
        if word in ['photo', 'piano', 'halo']:
            return word + 's'
        else:
            return word + 'es'

    return word + 's'

def mode_detecter(string):
    if string.endswith("?") or string.endswith("?'"):
        return "question"
    elif string.endswith("!") or string.endswith("!'"):
        return "Exclamation"
    elif string.endswith("?!") or string.endswith("!?"):
        return 'Can be either of question or exclamation'
    return "Neutral"

def rgb_to_hex(r , g , b ):
    r = max(0 , min(r , 255))
    g = max(0 , min(g , 255))
    b = max(0 , min(b , 255))
    hex = ["#"]
    hex_pattern = "0123456789ABCDEF"
    hex.append(hex_pattern[r // 16])
    hex.append(hex_pattern[r % 16])
    hex.append(hex_pattern[g // 16])
    hex.append(hex_pattern[g % 16])
    hex.append(hex_pattern[b // 16])
    hex.append(hex_pattern[b % 16])
    return "".join(hex)

def word_tringle(word):
    temp = ""
    for char in word:
        temp += char
        print(temp)

def email_checker(email):
    if " " in email:
        return False
    elif "@" and "."  not in email:
        return False
    elif '@' and "." in email:
        count = 0
        for char in email:
            if char == '@' or char == ".":
                count += 1
        if count > 2:
            return False
        elif "." in email.split("@")[0]:
            return False
    return True

import random

def dice_statics():
    statics = {}
    for i in range(1000):
        choice = random.randint(1,6)
        if choice in statics:
            statics[choice] += "*"
        else:
            statics[choice] = "*"
    for number in statics:
        print(number, end= " : ")
        print(statics[number])
    return 0





