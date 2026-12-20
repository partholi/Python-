import requests

r = requests.get("https://www.google.com")
print(r.text)

with open(".venv/dataofgoogle.html", "w") as file:
    file.write(r.text)