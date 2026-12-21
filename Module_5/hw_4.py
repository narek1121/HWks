words = ["ai", "tools", "help", "ai", "tools", "ai"]
freq = {}
for word in words:
    freq[word] = freq.get(word, 0) + 1
most_common = max(freq, key=freq.get)
print(most_common)
