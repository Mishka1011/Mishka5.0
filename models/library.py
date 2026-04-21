class Library:
    def __init__(self, book_names, book_counts, book_genres):
        self.book_names = book_names
        self.book_counts = book_counts
        self.book_genres = book_genres

    def has_book(self, book_name):
        try:
            index = self.book_names.index(book_name)
            return self.book_counts[index] > 0
        except ValueError:
            return False

    def get_book_genre(self, book_name):
        try:
            index = self.book_names.index(book_name)
            return self.book_genres[index]
        except ValueError:
            return None

    def get_books_by_genre(self, genre):
        result = []
        for i, name in enumerate(self.book_names):
            if self.book_genres[i] == genre and self.book_counts[i] > 0:
                result.append(name)
        return result

    def take_book(self, book_name):
        index = self.book_names.index(book_name)
        if self.book_counts[index] > 0:
            self.book_counts[index] -= 1
            return True
        return False
    def __str__(self):
        result = "Библиотека:\n"
        for i in range(len(self.book_names)):
            result += f"  {self.book_names[i]} - {self.book_counts[i]} шт., жанр: {self.book_genres[i]}\n"
        return result