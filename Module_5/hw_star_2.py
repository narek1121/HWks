from collections import defaultdict
words = ["ai", "tools", "help", "is", "learn", "good"]
by_length = {}
for word in words:
    size = len(word)
    if size not in by_length:
        by_length[size] = []
    by_length[size].append(word)
print(by_length)
