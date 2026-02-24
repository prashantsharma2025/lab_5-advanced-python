"""
Question 7: Advanced Navigation
- Find the string "Apple" and print its parent <td> tag
- Print all siblings of the first <td> tag
"""

from bs4 import BeautifulSoup

html = """<table>
<tr><td>Apple</td></tr>
<tr><td>Banana</td></tr>
</table>"""

soup = BeautifulSoup(html, "html.parser")

# 1. Find the string "Apple" and print its parent <td> tag
print("=== Find 'Apple' and its parent <td> tag ===")
apple_string = soup.find(string="Apple")
if apple_string:
    parent_td = apple_string.parent
    print(f"String found: '{apple_string}'")
    print(f"Parent <td> tag: {parent_td}")
else:
    print("String 'Apple' not found.")

# 2. Print all siblings of the first <td> tag
print("\n=== All siblings of the first <td> tag ===")
first_td = soup.find("td")
print(f"First <td>: {first_td}")

# Next siblings
print("\nNext siblings:")
for sibling in first_td.find_next_siblings():
    print(f"  {sibling}")

# Previous siblings
print("Previous siblings:")
for sibling in first_td.find_previous_siblings():
    print(f"  {sibling}")

# Using .next_siblings and .previous_siblings (includes NavigableString like newlines)
print("\nAll next siblings (including text nodes):")
for sibling in first_td.next_siblings:
    if sibling.strip() if isinstance(sibling, str) else True:
        print(f"  {repr(sibling)}")
