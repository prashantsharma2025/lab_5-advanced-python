"""
Question 5: Selectors and Navigation
- Extract all <p> tags with class "intro"
- Find the parent of the <a> tag
- Print the next sibling of the first <p> tag
"""

from bs4 import BeautifulSoup

html = """<html><body>
<p class="intro">Welcome</p>
<p class="intro">Learn Python</p>
<a href="https://python.org">Python</a>
</body></html>"""

soup = BeautifulSoup(html, "html.parser")

# 1. Extract all <p> tags with class "intro"
print("=== All <p> tags with class 'intro' ===")
intro_paragraphs = soup.find_all("p", class_="intro")
for p in intro_paragraphs:
    print(p)

# 2. Find the parent of the <a> tag
print("\n=== Parent of the <a> tag ===")
a_tag = soup.find("a")
print(f"Parent tag name: {a_tag.parent.name}")
print(f"Parent tag: {a_tag.parent}")

# 3. Print the next sibling of the first <p> tag
print("\n=== Next sibling of the first <p> tag ===")
first_p = soup.find("p")
next_sib = first_p.find_next_sibling()
if next_sib:
    print(f"Next sibling: {next_sib}")
else:
    print("No next sibling found.")
