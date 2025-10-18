# Day 3
# Task: Web Scraper for news headlines

## objectives
Build a simple web scraper that collects top news headlines from a website.

## Tools Used
1. Python
2. Requests
3. BeautifulSoup

## How it works
1. Fetches HTML content from a news site.
2. Parses the HTML using BeautifulSoup
3. Extracts all '<h2>' and '<title>' tags as headlines.
4. Saves the results to a 'headlines.txt' file.

## How to Run
1. Install required libraries:
```bash
     pip install requests beautifulsoup4
2. Run the Python script:
     Python news_scraper.py
3. Check the generated file(headlines.txt)
     headlines.txt

## outcome
Enter news website URL(e. g. https://www.bbc.com/news):https://www.bbc.com/news
Scraping headlines completed! 55 headlines saved to headlines.txt
