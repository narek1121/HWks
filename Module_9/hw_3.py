import re

class Text:
    def __init__(self, text):
        self.text = text

    def word_count(self):
        return len(re.findall(r"\w+", self.text))

    def sentence_count(self):
        parts = re.split(r"[.!?]+", self.text)
        return len([part for part in parts if part.strip()])

    def unique_count(self):
        words = re.findall(r"\w+", self.text.lower())
        return len(set(words))

t = Text("Hello world. Hello again!")
print(t.word_count(), t.sentence_count(), t.unique_count())
