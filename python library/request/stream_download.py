import requests
import time
from tqdm import tqdm

url = "https://wallpapercave.com/wp/wp8970848.jpg"
r = requests.get(url , stream=True)

total_expected_bits = int(r.headers["content-length"])

bits_downloaded = 0
print(total_expected_bits)
time.sleep(3)
print("strting the downloading process")

time.sleep(3)
progress_bar = tqdm(total = total_expected_bits , unit = "kb" , unit_scale = True)

with open("test.jpg" , "wb") as file:
    for chunk in r.iter_content(chunk_size = 20000):
        # print(bits_downloaded)
        progress_bar.update(len(chunk))
        file.write(chunk)
        bits_downloaded += 20000
print("download is finished")
progress_bar.close()