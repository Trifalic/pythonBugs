class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title):
        self.books.append(title)
        print(f"{title} added to library")

    def remove_book(self, title):
        if title in self.books:
            self.books.remove(title)
            print(f"{title} removed from library")
        else:
            print(f"{title} not found")

    def total_books(self):
        return len(self.books)

    def __str__(self):
        return f"Library has {self.total_books()} books: {self.books}"


# Test code
lib = Library()
lib.add_book("Python Basics")
lib.add_book("Advanced Python")
lib.remove_book("Java Essentials")
print(lib)  # Output: Library has 2 books: ['Python Basics', 'Advanced Python']
