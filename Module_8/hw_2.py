import re

dictionary = {"the", "cat", "sat", "on", "mat"}
text = "The cat sat on the mat with a dog"
misspelled = []
for word in re.findall(r"[a-z]+", text.lower()):
    if word not in dictionary:
        misspelled.append(word)
print(misspelled)
