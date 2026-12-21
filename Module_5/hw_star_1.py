from collections import Counter
text = "abracadabra"
letters = Counter(text.replace(" ", ""))
top_letter = letters.most_common(1)[0][0]
print(top_letter)
