import requests


url = "https://www.win-rar.com/fileadmin/winrar-versions/winrar/winrar-x64-712.exe"
r = requests.get(url , stream=True)


with open("test.exe" , "wb") as file:
    file.write(r.content)