# Magic methods = Dunder methods (double underscores ) __init__, __str__, __eq__

#                   They are automatically called by many of the python's built -in operations.
#                   They allow developers to define or customize the behaviour of objects

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"'{self.title}' by {self.author}"

    def __eq__(self, other):
        return self.title == other.title and self.author == other.author
    
book1 = Book("Atomic Habits", "Zaheer")
book2 = Book("Phoenix Seminar", "James Tracy")
book3 = Book("Atomic Habits", "Zaheer")

print(book2)
print(book1 == book3)
