class Reader:
    def __init__(self, first_name, last_name, patronymic, days_since_last_visit):
        self.first_name = first_name
        self.last_name = last_name
        self.patronymic = patronymic
        self.books_on_hand = []  # массив названий книг
        self.days_since_last_visit = days_since_last_visit

    def has_overdue_books(self):
        return self.days_since_last_visit > 14

    def return_books(self):
        self.books_on_hand = []

    def add_book(self, book_name):
        self.books_on_hand.append(book_name)

    def get_full_name(self):
        return f"{self.last_name} {self.first_name} {self.patronymic}"
    def __str__(self):
        status = "просрочка" if self.has_overdue_books() else "без просрочки"
        return (f"Читатель: {self.get_full_name()}\n"
                f"Книг на руках: {len(self.books_on_hand)}\n"
                f"Статус: {status}\n"
                f"Дней после посещения: {self.days_since_last_visit}")