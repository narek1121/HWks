import re

text = "elephant and cat and butterfly and zebra"
long_words = re.findall(r"\b[a-zA-Z]{6,}\b", text)
print(long_words)
