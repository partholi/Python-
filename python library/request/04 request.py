import requests

r = requests.post('https://httpbin.org/post', data={'key': 'rohan' , "name " : "manish"})
print(r.text)
r = requests.get("https://httpbin.org/get" )
print(r.text)