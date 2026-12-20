import re

text_to_search = '''
abcdefghijklmnopqurtuvwxyz
ABCDEFGHIJKLMNOPQRSTUVWXYZ
1234567890

Ha HaHa

MetaCharacters (Need to be escaped):
. ^ $ * + ? { } [ ] \\ | ( )

coreyms.com

321-555-4321
123.555.1234
123*555*1234
800-555-1234
900-555-1234

Mr. Schafer
Mr Smith
Ms Davis
Mrs. Robinson
Mr. T

cat 
mat
pat
bat

'''

sentence = 'Start a sentence and then bring it to an end'

# pattern = re.compile(r".")# matches every thing escept new lines "\n"
# pattern = re.compile(r"\d")# matches every digit between 0 - 9
# pattern = re.compile(r"\D") # matches every thing escept the digits between 0 - 9
pattern = re.compile(r"\w") # matches every word from a - z A - Z 0-9 and _
# pattern = re.compile(r"\W") # matches everything escept the words from a - z A - Z 0-9 and _
# pattern = re.compile(r"\s") # matches every space tab and newline [' ' , "  " , "\n" ]
# pattern = re.compile(r"\S")  # matches every things escept [' ' , "  " , "\n" ]
# pattern = re.compile(r"\bHa") # matches the word boundry at the start [' ' , "  " , "\n" ]
# pattern = re.compile(r"\BHa") # matches every thing escept the word boundry at the start
# pattern = re.compile(r"^Star") # matches the biginning of a string
# pattern = re.compile(r"end$") #matches the ending of a string
# pattern = re.compile(r"\d\d\d[-.]\d\d\d[-.]\d\d\d\d")# by adding this [] you spicify what you want at that spot
# pattern = re.compile(r'[89]00[-.]\d\d\d[-.]\d\d\d\d')
# pattern = re.compile(r'[1-5]') # by adding " - " between any car or num you can get up to that word
# pattern = re.compile(r'[^\d]') # by adding ^ in the [] you can exclude the char you mentioned ex [^\w] matches everything except the characters .
# pattern = re.compile(r'[^b]at')
# pattern = re.compile(r"\d{3}[-.]\d{3}[-.]\d{4}")# by adding {} you can spicify how many char you want to match , you can also five a range{2,3}
# pattern = re.compile(r"M(r|s|rs)\.?\s[A-Z]\w*")

matches = pattern.finditer(text_to_search)
for match in matches:
    print(match)



#
# with open("data.txt" , "r") as f:
#     contents = f.read()
#     matches = pattern.finditer(contents)
#     for match in matches:
#        print(match)



