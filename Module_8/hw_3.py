import re

text = "Пишите: anna@example.com, ivan@mgpu.edu и olga@mail.ru"
emails = re.findall(r"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}\b", text)
count = len(emails)
print(count)
