import string
import time

text = "Hello World"
temp = ""
missl = ""
for char in text:
    for i in string.printable:
        if char == i or char == " ":
            temp += char
            time.sleep(0.09)
            print(temp)
            break
        else:
            missl = temp
            missl += i
            time.sleep(0.039)
            print(missl)
            continue

