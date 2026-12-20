import argparse
import requests

def download_file(url , filename):
    if filename is None:
        filename = url.split("/")[-1]
    response = requests.get(url, stream=True)

    if response.status_code == 200:
        print("Request seccessfull proceding to download the file.")
        with open(filename , "wb") as f:
            f.write(response.content)
    else :
        print("Request has been denied check the url and try again.")
    return 0
args = argparse.ArgumentParser()

args.add_argument("url" , help = "url to download the file")
args.add_argument("-o", "--output" , help = "deicribtion to download the file" , default = None)

parser = args.parse_args()

print(parser.url)
print(parser.output)
download_file(parser.url , parser.output)


