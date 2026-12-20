import re

emails = '''
CoreyMSchafer@gmail.com
corey.schafer@university.edu
corey-321-schafer@my-work.net
unknownpartholi@gmail.com
'''

pattern = re.compile(r'.+@.+\..+')

with open("data.txt" , 'r') as f:
    file = f.read()
    matches = pattern.finditer(file)

for match in matches:
    print(match)
