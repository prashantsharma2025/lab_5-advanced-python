"""
Question 1: Basic HTML Request & Parsing
- Fetch HTML content of https://www.geeksforgeeks.org using requests
- Parse using BeautifulSoup and print the <title>
- Handle HTTP errors and network exceptions
"""

import requests
from bs4 import BeautifulSoup

url = "https://www.geeksforgeeks.org"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()  # Raise HTTPError for bad status codes

    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.find("title")
    if title:
        print("Page Title:", title.get_text())
    else:
        print("No <title> tag found.")

except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")
except requests.exceptions.ConnectionError as e:
    print(f"Connection Error: {e}")
except requests.exceptions.Timeout as e:
    print(f"Timeout Error: {e}")
except requests.exceptions.RequestException as e:
    print(f"Request Exception: {e}")
