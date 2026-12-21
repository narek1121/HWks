import re

text = "Hello   world\nPython  is\tgreat"
normalized = re.sub(r"\s+", " ", text).strip()
print(normalized)
