values = [3, 1, 4, 1, 2, 3, 5, 4, 2]
deduped = []
for value in values:
    if value not in deduped:
        deduped.append(value)
print(deduped)
