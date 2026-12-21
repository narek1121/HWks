text = "apple 5 banana 10 cherry 7 date 3"
total = 0
for part in text.split():
    if part.isdigit():
        total += int(part)
print(total)
