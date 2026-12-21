class Word:
    def __init__(self, word, frequency):
        self.word = word
        self.frequency = frequency

    def __lt__(self, other):
        return self.frequency < other.frequency

    def __repr__(self):
        return f"Word({self.word!r}, {self.frequency})"

words = [Word("the", 5), Word("cat", 1), Word("and", 3)]
words.sort()
top = [w.word for w in words]
print(top)
