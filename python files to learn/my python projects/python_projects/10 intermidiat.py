from functools import reduce


def coded(text):
    for char in text:
        if char in 'aeiou':
            return text[:] + "way"
        else:
            return text[1:] + text[0] + "ay"


def morse(text):
    morse_coded = {
        'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
        'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
        'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
        'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
        'Y': '-.--', 'Z': '--..', '1': '.----', '2': '..---', '3': '...--',
        '4': '....-', '5': '.....', '6': '-....', '7': '--...', '8': '---..',
        '9': '----.', '0': '-----', ' ': '/'
    }
    coded_text = ""
    for char in text:
        if char.upper() in morse_coded:
            coded_text += morse_coded[char.upper()]
    return coded_text


def perfect(num):
    perfect_divesor = []
    sum_of_divesor = 0
    for i in range(1, num):
        if num % i == 0:
            perfect_divesor.append(i)
    for j in perfect_divesor:
        sum_of_divesor += j
    if sum_of_divesor == num:
        return "The number is perfect."
    return "The number is not perfect."


import re


def count_word(file):
    with open(file, "r") as f:
        count_words = {}
        file_content = f.read()
        pattern = re.compile(r"\w+[.,']?")
        matches = pattern.findall(file_content)
        for match in matches:
            if match.lower() not in count_words:
                if match.lower() == match.lower()[:-1] + "," or match.lower() == match.lower()[:-1] + ".":
                    count_words[match.lower()[:-1]] += 1
                    continue
                count_words[match] = 1
            else:
                count_words[match] += 1
    return count_words


def deside_winner(tic_tac_toe):
    win_cases = [
        # Rows
        [(0, 0), (0, 1), (0, 2)],
        [(1, 0), (1, 1), (1, 2)],
        [(2, 0), (2, 1), (2, 2)],
        # Columns
        [(0, 0), (1, 0), (2, 0)],
        [(0, 1), (1, 1), (2, 1)],
        [(0, 2), (1, 2), (2, 2)],
        # Diagonals
        [(0, 0), (1, 1), (2, 2)],
        [(0, 2), (1, 1), (2, 0)]
    ]
    for case in win_cases:
        values = [tic_tac_toe[r][w] for r, w in case]
        if values[0] == values[1] == values[2] and values[0] in ("X", "O"):
            return f"player {values[0]}"

    if not all(value for row in tic_tac_toe for value in row):
        return "NO winner have to play more"

    return "Its a Draw"


def armstrong(num):
    lenght = 0
    digit_lis = []
    for digit in str(num):
        lenght += 1
        digit_lis.append(int(digit))
    digit_lis = list(map(lambda x: x ** 3, digit_lis))
    if num == reduce(lambda x, y: x + y, digit_lis):
        return "The number is an armstrong"
    return "the number is not an armstrong"


def pascals(no_row):
    tringle = []
    for row in range(0, no_row):
        if row == 0:
            tringle.append([1])
        else:
            tringle.append([i for i in range(row + 1)])
            tringle[row][0] = 1
            tringle[row][-1] = 1
            if row >= 2:
                for l in range(row):
                    if l < 1 or l == row:
                        continue
                    tringle[row][l] = tringle[row - 1][l - 1] + tringle[row - 1][l]
    for rows in tringle:
        print(rows)


def checksum(num):
    clean = num.replace("-", "").upper()
    if len(clean) != 10 or not clean[:-1].isdigit() or clean[-1] not in "0123456789X":
        return "The number is not valid"

    total = 0
    i = 1
    for digit in clean[:]:
        if digit == "X":
            digit = 10
        total += int(digit) * i
        i += 1
    if total % 11 == 0:
        return "The number is valid"
    return "The number is not valid"


def string_compiler(string):
    count_letters = {}
    for letter in string:
        if letter.lower() not in count_letters:
            count_letters[letter.lower()] = 1
        else:
            count_letters[letter.lower()] += 1
    lis = []
    for letter in count_letters:
        lis.append(str(count_letters[letter]))
        lis.append(letter)
    return "".join(lis)

print(string_compiler("hadhgadhgljafiahegrgla"))

print(checksum("123456789X"))

pascals(6)
print(armstrong(78))
print(deside_winner([["X", "O", "X"],
          ["O", "X", "O"],
          ["O", "X", "X"]]))


print(count_word("myfile.txt"))
print(perfect(28))
print(morse("rohan"))
