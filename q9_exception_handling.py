"""
Question 9: Exception Handling
- Modify table scraping program to gracefully handle:
  - Timeout
  - HTTPError
  - RequestException
  - AttributeError if the table is not found
"""

import requests
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/List_of_countries_by_population_(United_Nations)"

try:
    # Set a timeout to handle slow responses
    response = requests.get(url, timeout=10)

    # Raise an HTTPError for bad status codes (4xx, 5xx)
    response.raise_for_status()

    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")

    # Find the first wikitable — may raise AttributeError if None
    table = soup.find("table", {"class": "wikitable"})

    if table is None:
        raise AttributeError("No table with class 'wikitable' found on the page.")

    rows = table.find_all("tr")
    print(f"Successfully scraped {len(rows)} rows from the table.\n")

    # Print first 10 rows as example
    for i, row in enumerate(rows[:10]):
        cells = row.find_all(["th", "td"])
        cell_values = [cell.get_text(strip=True) for cell in cells]
        print(f"Row {i}: {cell_values}")

    if len(rows) > 10:
        print(f"\n... and {len(rows) - 10} more rows.")

except requests.exceptions.Timeout:
    print("Error: The request timed out. The server took too long to respond.")
    print("Suggestion: Try again later or increase the timeout value.")

except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")
    print(f"Status Code: {e.response.status_code}")
    print("Suggestion: Check if the URL is correct and the page exists.")

except requests.exceptions.ConnectionError:
    print("Error: Failed to establish a connection.")
    print("Suggestion: Check your internet connection or the URL.")

except requests.exceptions.RequestException as e:
    print(f"Request Exception: {e}")
    print("Suggestion: An unexpected error occurred with the request.")

except AttributeError as e:
    print(f"Parsing Error: {e}")
    print("Suggestion: The page structure may have changed. Inspect the HTML manually.")

except Exception as e:
    print(f"Unexpected Error: {type(e).__name__}: {e}")
