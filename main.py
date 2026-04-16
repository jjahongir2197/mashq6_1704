class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

    def borrow(self):
        if self.available:
            self.available = False
            print(self.title, "olib ketildi")
        else:
            print(self.title, "mavjud emas")

    def return_book(self):
        if not self.available:
            self.available = True
            print(self.title, "qaytarildi")

    def show_book(self):
        status = "Mavjud" if self.available else "Band"
        print(self.title, "-", self.author, "-", status)


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def show_books(self):
        print("Kutubxona kitoblari:")
        for book in self.books:
            book.show_book()

    def find_book(self, title):
        for book in self.books:
            if book.title == title:
                return book
        return None


def main():
    b1 = Book("Python", "Aliyev")
    b2 = Book("HTML", "Karimov")

    lib = Library()

    lib.add_book(b1)
    lib.add_book(b2)

    lib.show_books()

    book = lib.find_book("Python")

    if book:
        book.borrow()

    lib.show_books()


main()
