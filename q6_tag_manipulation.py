"""
Question 6: Tag Manipulation
- Change the tag name from <b> to <strong>
- Add an id="greeting" attribute
- Replace the text "Hello" with "Hi there"
"""

from bs4 import BeautifulSoup

html = '<b class="boldest">Hello</b>'
soup = BeautifulSoup(html, "html.parser")

tag = soup.find("b")
print("Original tag:", tag)

# 1. Change the tag name to <strong>
tag.name = "strong"
print("\nAfter changing tag name to <strong>:", tag)

# 2. Add an id="greeting" attribute
tag["id"] = "greeting"
print("After adding id='greeting':", tag)

# 3. Replace the text "Hello" with "Hi there"
tag.string.replace_with("Hi there")
print("After replacing text:", tag)

print("\nFinal HTML:", soup)
