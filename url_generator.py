###
# This script generates a urls.txt file suitable for usage with aria2c
# It takes multiple URLs to a Myrient folder as input via stdin
# Hit enter at the prompt to generate the file from inputted URLs
###

import requests
from bs4 import BeautifulSoup
import urllib.parse

def get_all_files(url):
    files = []
    response = requests.get(url)
    soup = BeautifulSoup(response.content)
    table = soup.find("table", {"id": "list"})
    rows = table.find("tbody").find_all("tr")
    for row in rows:
        link = row.find("a")
        rel_uri = link.get("href").strip()
        if (rel_uri == "../" or rel_uri == "./"):
            continue
        if (url[-1] != '/'):
            url[-1] += '/'
        if (rel_uri[-1] == '/'):
            files.extend(get_all_files(url + rel_uri))
        else:
            files.append(url + rel_uri)
    return files

urls = []
urls_to_download = []
while True:
    url = input(">>> ").strip()
    if (url == ""):
        break
    urls.append(url)

for url in urls:
    urls_to_download.extend(get_all_files(url))

with open("./urls.txt", 'w') as file:
    for url in urls_to_download:
        file.write(url + "\n")
        directory = urllib.parse.unquote('/'.join(url.split('/')[4:]))
        file.write(f"  dir=./{directory}\n")
