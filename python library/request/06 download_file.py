import requests
from PIL import Image
from io import BytesIO


r = requests.get("https://wallpapercave.com/wp/wp8970848.jpg" , stream=True)
i = Image.open(BytesIO(r.content))

fp = open('test.jpg', 'wb')
i.save(fp)
fp.close()