"""
Challenge 01: Scrape Wikipedia h2 Headers

Use the 'requests' and 'BeautifulSoup' libraries to fetch the Wikipedia page on Python (programming language).

Your task is to:
1. Download the HTML of the page.
2. Parse all '<h2>' section headers.
3. Store the clean header titles in a list.
4. Print the total count and display the first 10 section titles.
"""

import requests
from bs4 import BeautifulSoup

URL = "https://www.geo.tv/latest/647621-conviction-after-conviction-shrinks-imran-khans-chances-of-securing-release"

def get_h2_headers(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Failed to fetch page: \n {e}")
        return []
    
    soup = BeautifulSoup(response.text, 'html.parser')
    h2_tags = soup.find_all('h2')
    # print(h2_tags)
    headers = []
    for tag in h2_tags:
        header_text = tag.get_text(strip=True)
        headers.append(header_text)
    print(headers)

get_h2_headers(URL) 