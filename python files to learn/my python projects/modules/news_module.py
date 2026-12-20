
import json
import requests

query = input("the type of news you want to get . :- ")

url = f"https://newsapi.org/v2/everything?q={query}&from=2025-06-05&sortBy=publishedAt&apiKey=64586e069a834cda890d0b29833b8a71"

response = requests.get(url)
text = response.text
data = json.loads(text)
print(data)
i = 1
for article in data['articles']:
    if i == 20:
        break
    print(article["title"])
    print(article["description"])
    print(article["url"])
    print("--------------------------")
    i = 1 + i





