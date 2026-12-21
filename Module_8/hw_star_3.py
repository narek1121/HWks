import re

text = "Visit https://example.com or http://test.org/page and not ftp://x.com"
urls = re.findall(r'https?://[^\s<>"]+', text)
urls = [url.rstrip(".,!?;:") for url in urls]
print(urls)
