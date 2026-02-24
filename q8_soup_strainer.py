"""
Question 8: Using SoupStrainer
- Parse only <a> tags from HTML using SoupStrainer
- Print the parsed result
"""

from bs4 import BeautifulSoup, SoupStrainer

html = """<html>
<a href="page1.html">Page 1</a>
<p>Paragraph</p>
<a href="page2.html">Page 2</a>
</html>"""

# SoupStrainer to parse only <a> tags
only_a_tags = SoupStrainer("a")

# Parse with the strainer — only <a> tags will be in the tree
soup = BeautifulSoup(html, "html.parser", parse_only=only_a_tags)

print("=== Parsed result (only <a> tags) ===")
print(soup)

print("\n=== Individual <a> tags ===")
for tag in soup:
    if tag.name == "a":
        print(f"Text: {tag.get_text()}  |  href: {tag.get('href')}")
