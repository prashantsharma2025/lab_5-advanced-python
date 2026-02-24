"""
Question 2: Extract Links
- Using parsed HTML from Q1, extract and print the first 5 hyperlinks (<a> tags) with their text
- Use both .find() and .find_all() methods
"""

import requests
from bs4 import BeautifulSoup

url = "https://www.geeksforgeeks.org"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Using .find() - returns the first <a> tag
    print("=== Using .find() ===")
    first_link = soup.find("a")
    if first_link:
        print(f"Text: {first_link.get_text(strip=True)}")
        print(f"URL : {first_link.get('href')}")
    print()

    # Using .find_all() - returns all <a> tags, we take first 5
    print("=== Using .find_all() - First 5 Links ===")
    all_links = soup.find_all("a", limit=5)
    for i, link in enumerate(all_links, 1):
        text = link.get_text(strip=True)
        href = link.get("href", "No href")
        print(f"{i}. Text: {text}")
        print(f"   URL : {href}")
        print()

except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")
except requests.exceptions.ConnectionError as e:
    print(f"Connection Error: {e}")
except requests.exceptions.Timeout as e:
    print(f"Timeout Error: {e}")
except requests.exceptions.RequestException as e:
    print(f"Request Exception: {e}")
