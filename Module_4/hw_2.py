text = "AI tools help learn English AI tools help"
unique = []
for word in text.split():
    if word not in unique:
        unique.append(word)
print(unique)
