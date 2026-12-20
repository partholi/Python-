import asyncio
import requests
from tqdm import tqdm

print("hi")

async def function1():
    response = requests.get("https://www.win-rar.com/fileadmin/winrar-versions/winrar/winrar-x64-712.exe")
    total_expected_bits = int(response.headers["content-length"])

    bits_downloaded = 0

    print("starting the downloading process")
    progress_bar = tqdm(total=total_expected_bits, unit="kb", unit_scale=True)

    with open("wallpaper1.exe", "wb") as file:
        for chunk in response.iter_content(chunk_size=20000):
            progress_bar.update(len(chunk))
            file.write(chunk)
            bits_downloaded += 20000
    print("download is finished")
    progress_bar.close()

async def function2():
    response = requests.get("https://www.win-rar.com/fileadmin/winrar-versions/winrar/winrar-x64-712.exe")
    total_expected_bits = int(response.headers["content-length"])

    bits_downloaded = 0

    print("starting the downloading process")
    progress_bar = tqdm(total=total_expected_bits, unit="kb", unit_scale=True)

    with open("wallpaper2.exe", "wb") as file:
        for chunk in response.iter_content(chunk_size=20000):
            progress_bar.update(len(chunk))
            file.write(chunk)
            bits_downloaded += 20000
    print("download is finished")
    progress_bar.close()

async def function3():
    response = requests.get("https://www.win-rar.com/fileadmin/winrar-versions/winrar/winrar-x64-712.exe")
    total_expected_bits = int(response.headers["content-length"])

    bits_downloaded = 0

    print("starting the downloading process")
    progress_bar = tqdm(total=total_expected_bits, unit="kb", unit_scale=True)

    with open("wallpaper3.exe", "wb") as file:
        for chunk in response.iter_content(chunk_size=20000):
            progress_bar.update(len(chunk))
            file.write(chunk)
            bits_downloaded += 20000
    print("download is finished")
    progress_bar.close()

async def main():
    l = await asyncio.gather(function1(), function2(), function3())
    print(l)

asyncio.run(main())
