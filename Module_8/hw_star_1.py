import re

text = "AI helps learn"
positions = []
for match in re.finditer(r"\b[a-zA-Z]+\b", text):
    positions.append(match.span())
print(positions)
