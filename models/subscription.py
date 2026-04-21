class Subscription:
    def __init__(self, reader_name, desired_books):
        self.reader_name = reader_name
        self.desired_books = desired_books
        self.given_books = []

    def check_book(self, book_name, library):
        return library.has_book(book_name)

    def check_books(self, reader, library):
        self.given_books = []
        for book in self.desired_books:
            if library.has_book(book):
                self.given_books.append(book)
                library.take_book(book)
                reader.add_book(book)
        return len(self.given_books) > 0

    def print_info(self):
        if self.given_books:
            print("\nАБОНЕМЕНТ ОФОРМЛЕН")
            print(f"Читатель: {self.reader_name}")
            print(f"Выданные книги: {', '.join(self.given_books)}")
        else:
            print("\nНЕ УДАЛОСЬ ВЫДАТЬ КНИГИ")
            print(f"Читатель: {self.reader_name}")
            print("Ни одна из желаемых книг не найдена")