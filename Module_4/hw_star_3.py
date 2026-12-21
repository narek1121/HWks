words = ["ai", "tools", "help", "ai", "tools", "help", "ai"]
freq = {}
for word in words:
    freq[word] = freq.get(word, 0) + 1
print(freq)
