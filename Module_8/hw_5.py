import re

text = 'He said "hello" and "world"'
quoted = re.findall(r'"(\w+)"', text)
print(quoted)
