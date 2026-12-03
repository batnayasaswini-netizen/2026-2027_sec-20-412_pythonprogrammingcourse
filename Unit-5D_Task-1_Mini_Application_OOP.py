class Library:
    def __init__(self):
        self.books = ["Python", "Java", "C"]

    def display(self):
        print("Books:", self.books)

    def issue(self, book):
        if book in self.books:
            self.books.remove(book)
            print(book, "issued")
        else:
            print("Book not available")


l = Library()
l.display()
l.issue("Python")
l.display()