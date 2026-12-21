text = "AI helps learn English. Python is a language. Practice makes perfect."
sentences = []
for part in text.split("."):
    part = part.strip()
    if part:
        sentences.append(part)
print(sentences)
