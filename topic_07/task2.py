class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f"{self.title} ({self.author})"

    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.pages})"

    def __len__(self):
        return self.pages

    def __eq__(self, other):
        return self.title == other.title and self.author == other.author

    def __lt__(self, other):
        return self.pages < other.pages

    def __add__(self, other):
        return self.pages + other.pages


b1 = Book("Kobzar", "Taras Shevchenko", 320)
b2 = Book("Zakhar Berkut", "Ivan Franko", 210)
b3 = Book("Kobzar", "Taras Shevchenko", 320)

print("__init__:", b1.title, b1.author, b1.pages)
print("__str__:", str(b1))
print("__repr__:", repr(b2))
print("__len__:", len(b1))
print("__eq__:", b1 == b3, b1 == b2)
print("__lt__:", b2 < b1)
print("__add__:", b1 + b2)
print("sorted with __lt__:", sorted([b1, b2]))