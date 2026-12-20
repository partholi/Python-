import os

def deleat(folder):
    for filename in os.listdir(folder):
        os.remove(os.path.join(f"{folder}/{filename}"))

def createfile(type):
    lis = ['ssdf', 'nksdjn', 'ksjhks', 'kjsdd', 'sdhks', 'jdfj', 'hgsdku']
    for i in lis:
        with open(f"data/{i}.{type}", 'w') as f:
            pass

def cleanfolders(folder , filetype):
    all_files = os.listdir(folder)
    i = 1
    for file in all_files:
        if file.split('.')[-1] != filetype:
            continue
        os.rename(f"{folder}/{file}" , f"{folder}/{i}.{filetype}")
        i += 1
    return 0


# cleanfolders("data","jasom")
# createfile("jasom")
# deleat("data")