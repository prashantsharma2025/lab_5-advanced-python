"""
Question 3: Extract Headings
- Scrape all <h2> headings from a webpage and store them in a list
- Scrape all <a> tags from a webpage and store them in a list
- Save the headings to a CSV file named headings.csv
"""

import requests
from bs4 import BeautifulSoup
import csv

url = "https://www.geeksforgeeks.org"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Scrape all <h2> headings and store in a list
    h2_tags = soup.find_all("h2")
    headings_list = [h2.get_text(strip=True) for h2 in h2_tags]

    print("=== All <h2> Headings ===")
    for i, heading in enumerate(headings_list, 1):
        print(f"{i}. {heading}")

    # Scrape all <a> tags and store in a list
    a_tags = soup.find_all("a")
    links_list = [
        {"text": a.get_text(strip=True), "href": a.get("href", "")}
        for a in a_tags
    ]

    print(f"\nTotal <a> tags found: {len(links_list)}")
    print("=== First 10 <a> Tags ===")
    for i, link in enumerate(links_list[:10], 1):
        print(f"{i}. Text: {link['text']}  |  URL: {link['href']}")

    # Save headings to CSV file
    with open("headings.csv", "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["S.No", "Heading"])
        for i, heading in enumerate(headings_list, 1):
            writer.writerow([i, heading])

    print(f"\nHeadings saved to headings.csv ({len(headings_list)} headings)")

except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")
except requests.exceptions.ConnectionError as e:
    print(f"Connection Error: {e}")
except requests.exceptions.Timeout as e:
    print(f"Timeout Error: {e}")
except requests.exceptions.RequestException as e:
    print(f"Request Exception: {e}")
