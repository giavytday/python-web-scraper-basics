import requests
from bs4 import BeautifulSoup

# The URL of the page we want to scrape
url = "http://www.ibm.com"

# 1. Download the contents of the webpage
# We use .text to get the raw HTML code
print(f"Downloading content from {url}...")
data = requests.get(url).text

# 2. Create a BeautifulSoup object (The Translator)
# This parses the raw HTML into a searchable tree
soup = BeautifulSoup(data, "html.parser")

# 3. Scrape all links
# We find all 'a' tags (anchors) that actually have a link (href)
print("\nFound the following links on the page:")
for link in soup.find_all('a', href=True):
    # .get('href') extracts just the URL from the tag
    print(link.get('href'))