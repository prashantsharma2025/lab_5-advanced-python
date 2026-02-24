"""
Question 4: Scrape Wikipedia Table
- Scrape all rows from the first table on Wikipedia: List of countries by population
- Print each row as a list of cell values
- Handle encoding and exceptions
"""

import requests
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/List_of_countries_by_population_(United_Nations)"

try:
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    response.encoding = "utf-8"  # Ensure proper encoding

    soup = BeautifulSoup(response.text, "html.parser")

    # Find the first table with class 'wikitable'
    table = soup.find("table", {"class": "wikitable"})

    if table is None:
        print("No table found on the page.")
    else:
        rows = table.find_all("tr")
        print(f"Total rows found: {len(rows)}\n")

        for i, row in enumerate(rows):
            # Extract header cells (<th>) and data cells (<td>)
            cells = row.find_all(["th", "td"])
            cell_values = [cell.get_text(strip=True) for cell in cells]
            print(f"Row {i}: {cell_values}")

except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")
except requests.exceptions.ConnectionError as e:
    print(f"Connection Error: {e}")
except requests.exceptions.Timeout as e:
    print(f"Timeout Error: {e}")
except requests.exceptions.RequestException as e:
    print(f"Request Exception: {e}")
except UnicodeDecodeError as e:
    print(f"Encoding Error: {e}")
