import requests

r = requests.put('https://httpbin.org/put', data= {"a" : 1 , "b": 2 , "c": 3})
print(r.text)