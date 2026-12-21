class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def info(self):
        return f"{self.title} — {self.author}, {self.year}"

book = Book("1984", "Orwell", 1949)
print(book.info())
