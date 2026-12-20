def valid_password(password):
    if len(password) < 8:
        return "Not valid password"

    has_upper = False
    has_lower = False
    has_numbers = False
    has_symbols = False
    for char in password:
        if char in """?><{}[]().,"':;""":
            return "invalid characters in the password"
        if 65 <= ord(char) <= 90:
            has_upper = True
            break
    for char in password:
        if 97 <= ord(char) <= 122:
            has_lower = True
            break
    for char in password:
        if char in "1234567890":
            has_numbers = True
            break
    for char in password:
        if char in "!@#$%^&*":
            has_symbols = True
    if has_symbols and has_numbers and has_lower and has_upper:
        return "Verry strong"
    elif has_symbols and has_numbers and has_lower and not has_upper:
        return "Strong in different way"
    elif has_symbols and not has_numbers and has_lower and has_upper:
        return "Strong"
    elif not has_symbols and has_numbers and has_lower and has_upper:
        return "medium"
    elif not has_symbols and not has_numbers and has_lower and has_upper:
        return "Weak"
    else:
        return "very weak"

def time_difference(time1 , time2):
    hours_minuets = []
    hours_minuets.append(time1.split(":"))
    hours_minuets.append(time2.split(":"))
    time1_minutes = int(hours_minuets[0][0]) * 60 + int(hours_minuets[0][1])
    time2_minutes = int(hours_minuets[1][0]) * 60 + int(hours_minuets[1][1])
    if time1_minutes < time2_minutes:
        return time2_minutes - time1_minutes
    return (time2_minutes + (24 * 60)) - time1_minutes

def ascii_pattern(string):
    for row in range(1,4):
        if row == 1 or row == 3:
            for char in string:
                if string[-1] == char:
                    print(char * 3 )
                    continue
                print(char * 3 ,  end=" ")
        if row == 2 :
            for char in string:
                if char == string[-1]:
                    print(f"{char} {char}")
                    continue
                print(f"{char} {char}" , end=" ")
    return 0

def scrambled(string , words_list):
    word = ""
    string = string.lower()
    for words in words_list:
        words = words.lower()
        if len(words) == len(string) and sorted(words) == sorted(string):
            word += words + " "
    return word

def capitalizer(string):
    string = string.split(" ")
    newstring = ""
    for words in string:
        words = words.lower()
        if words in ("the" , "of" , "a" , "to" , "is" ,"be"):
            newstring += words + " "
        else:
            newstring += words[0].upper() + words[1:] + " "
    return newstring

def csv_parser(string):
    collumn = []
    current_row = []
    parsed_csv = []
    in_collen = False
    i = 0
    while i < len(string):
        char = string[i]
        if char == '"':
            if in_collen and i+1 < len(string) and string[i + 1] == '"':
                current_row.append('"')
                i += 1
            else:
                in_collen = not in_collen
        elif char == "\n" and not in_collen:
            collumn.append( "".join(current_row))
            parsed_csv.append(collumn)
            current_row = []
            collumn = []
        elif char == "," and not in_collen:
            collumn.append("".join(current_row))
            current_row = []

        else:
            current_row.append(char)
        i += 1

    # if current_row or collumn:
    #     collumn.append(''.join(current_row))
    # if collumn:
    #     parsed_csv.append(collumn)
    if current_row:
        collumn.append("".join(current_row))
        parsed_csv.append(collumn)
    return parsed_csv

def roman_converter(integer):
    if integer > 1000:
        return f"The number {integer} is too high"

    val = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    syms = ['M', 'CM', 'D', 'CD', 'C', 'XC', 'L', 'XL', 'X', 'IX', 'V', 'IV', 'I']

    i = 0
    roman = ""
    while integer > 0:
        for j in range(integer // val[i]):
            roman += syms[i]
            integer -= val[i]
        i += 1
    return roman

def string_correcter(string):
    string = string.split(" ")
    for ind, word in enumerate(string):
        if word.lower() in ["the", "of", "to", "is", "it","and", "be"]:
            continue
        elif ind == 0:
            if sorted(word) == sorted("the"):
                string[ind] = "The"
        elif word == "i":
            string[ind] = "I"
        elif len(word) == 2:
            string[ind] = word[::-1]
        elif len(word) == 3:
            if sorted(word) == sorted("the"):
                string[ind] = "the"
            elif sorted(word) == sorted("and"):
                string[ind] = "and"
    return " ".join(string)



def count_emoji(string):
    string = string.split(' ')
    count = 0
    for word in string:
        if word in emoji.EMOJI_DATA:
            count += 1
    return count


print(string_correcter("hte name si hte rohan dna i am a teenager"))
# print(roman_converter(1000))
# print(csv_parser('Name,Age,City\n"John, Doe",30,"New "York""'))
# print(capitalizer("this's , is a string that needs to be capitalized."))
# print(scrambled("hello", ["Hello", "world"]))
# ascii_pattern("rohan")
# print(time_difference("23:30", "00:15"))
print(valid_password("Rohan@123"))