# import language

# with open("myfile.txt", "w") as f:
#     f.write("Hi this is the first content of this file so it does not contain any this importent.")

# with open("myfile.txt", "a") as f:
#     f.write("\nThis is the second time I'm adding somthing in this file so it also doesn't cotain anything importent.")

# with open("myfile.txt" , "r") as f:
#     content = f.read()
#     encoded_cotent = language.encode(content)
#     print(encoded_cotent)

# with open("mytext.txt", "w") as f:
#     f.write(encoded_cotent)
# with open("mytext.txt" , "r") as f:
#     print(f.read()) 


with open("../all files/student score.txt", "w") as f:
    f.writelines("36,57,78\n57,57,88\n35,76,86")
with open("../all files/student score.txt", "r") as f:
    i = 1
    while True:
        lines = f.readline()
        if not lines :
            break
        marks1 = lines.split(",")[0]
        marks2 = lines.split(",")[1]
        marks3 = lines.split(",")[2]
        print(f"marks of student {i} in eng is {marks1}")
        print(f"marks of student {i} in maths is {marks2}")
        print(f"marks of student {i} in science is {marks3}")
        i += 1
        

