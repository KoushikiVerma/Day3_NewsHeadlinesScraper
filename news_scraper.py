#News Scraper
#Simple News Headlines scraper
# Tools: Python, Requests, BeautifulSoup

import requests
from bs4 import BeautifulSoup

# Targeted website
url = input("Enter news website URL(e. g. https://www.bbc.com/news):")
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)
html_content = response.text


#parcing html using BeautifulSoup
soup = BeautifulSoup(html_content, "html.parser")

#find all headlines or head tags or <h2> or title tags
headlines = []

#extract h2 tags
for h2 in soup.find_all("h2"):
    text = h2.get_text(strip=True)
    if text:
        headlines.append(text)

#extracting title tag
title = soup.title.string if soup.title else None
if title:
    headlines.insert(0, title.strip())

#save headlines to a text file
with open("headlines.txt", "w", encoding="utf-8") as file:
    for index, headlines in enumerate(headlines, start=1):
        file.write(f"{index}. {headlines} \n")

print(f"Scraping headlines completed! {len(headlines)} headlines saved to headlines.txt")
