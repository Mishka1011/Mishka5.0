from models.reader import Reader
from models.library import Library
from models.subscription import Subscription

def create_library():
    book_names = [
        "Война и мир",
        "Преступление и наказание",
        "Мастер и Маргарита",
        "Евгений Онегин",
        "Мёртвые души"
    ]
    book_counts = [3, 2, 4, 1, 2]
    book_genres = [
        "Роман",
        "Роман",
        "Мистика",
        "Поэма",
        "Поэма"
    ]
    return Library(book_names, book_counts, book_genres)
def input_reader():
    print("\nВВОД ДАННЫХ ЧИТАТЕЛЯ")
    first_name = input("Имя: ")
    last_name = input("Фамилия: ")
    patronymic = input("Отчество: ")
    days = int(input("Количество дней после последнего посещения: "))
    reader = Reader(first_name, last_name, patronymic, days)

    has_books = input("Есть ли книги на руках? (да/нет): ").lower() == "да"
    if has_books:
        print("Введите названия книг (через запятую):")
        books_input = input()
        reader.books_on_hand = [b.strip() for b in books_input.split(",")]
    return reader

def input_desired_books():
    print("\nВведите желаемые книги (через запятую):")
    books_input = input()
    return [b.strip() for b in books_input.split(",")]

def main():
    library = create_library()
    print(library)

    reader = input_reader()
    print("\n" + str(reader))

    if reader.has_overdue_books():
        print("\nВНИМАНИЕ! У читателя просрочка (более 14 дней).")
        answer = input("Хотите сдать книги? (да/нет): ").lower()
        if answer == "да":
            reader.return_books()
            print("Книги сданы. Книг на руках: 0")
        else:
            print("Без сдачи книг выдача невозможна.")
            return

    desired_books = input_desired_books()

    subscription = Subscription(reader.get_full_name(), desired_books)

    if subscription.check_books(reader, library):
        subscription.print_info()
    else:
        print("\nЖелаемые книги отсутствуют.")
        for book in desired_books:
            genre = library.get_book_genre(book)
            if genre:
                alternatives = library.get_books_by_genre(genre)
                if alternatives:
                    print(f"В жанре '{genre}' есть: {', '.join(alternatives)}")
                    answer = input(f"Взять '{alternatives[0]}' вместо '{book}'? (да/нет): ")
                    if answer == "да":
                        subscription.given_books = [alternatives[0]]
                        library.take_book(alternatives[0])
                        reader.add_book(alternatives[0])
                        subscription.print_info()
                        return

        print("К сожалению, нет доступных книг.")
    print("\nИТОГОВОЕ СОСТОЯНИЕ")
    print(reader)
    print("\n" + str(library))
if __name__ == "__main__":
    main()