from collections import Counter
poem = "the cat sat on the mat the cat was happy"
words = poem.lower().split()
total_words = len(words)
unique_count = len(set(words))
most_common = Counter(words).most_common(1)[0][0]
print(total_words, unique_count, most_common)
