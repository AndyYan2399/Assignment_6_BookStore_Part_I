import math
import sqlite3
from pathlib import Path

DB_NAME = Path(__file__).with_name("bookstore.db")


def print_divider() -> None:
    print("\n" + "-" * 40)


def pause() -> None:
    input("\nPress Enter to continue...")


def print_menu() -> None:
    print_divider()
    print("Bookstore Menu")
    print("1. View all categories")
    print("2. View all books")
    print("3. View books in a category")
    print("4. Search books by title")
    print("5. Add a new book")
    print("6. Update a book price")
    print("7. Delete a book")
    print("8. Quit")
    print("9. Search books by author")


def welcome_screen() -> None:
    print_divider()
    print("Welcome to Backbeat Books")
    print("Use the menu to browse and manage your books.")
    pause()


def view_categories(cursor: sqlite3.Cursor) -> None:
    cursor.execute(
        "SELECT categoryId, categoryName, categoryImage FROM category ORDER BY categoryId"
    )
    rows = cursor.fetchall()

    print_divider()
    print("Categories")

    if rows:
        for category_id, name, image in rows:
            print(f"{category_id}. {name} | {image}")
    else:
        print("No categories found.")


def view_books(cursor: sqlite3.Cursor) -> None:
    cursor.execute(
        """
        SELECT bookId, title, author, price, image, readNow
        FROM book
        ORDER BY title
        """
    )
    rows = cursor.fetchall()

    print_divider()
    print("Books")

    if rows:
        for book_id, title, author, price, image, read_now in rows:
            availability = "Yes" if read_now else "No"
            print(f"{book_id}. {title} | {author} | ${price:.2f} | {image} | Read now: {availability}")
    else:
        print("No books found.")


def view_books_in_category(cursor: sqlite3.Cursor) -> None:
    category_id = input("Enter a category id: ").strip()

    cursor.execute(
        """
        SELECT book.bookId, book.title, book.author, category.categoryName
        FROM book
        JOIN category ON book.categoryId = category.categoryId
        WHERE category.categoryId = ?
        ORDER BY book.title
        """,
        (category_id,)
    )
    rows = cursor.fetchall()

    print_divider()
    print("Books in category")

    if rows:
        for book_id, title, author, category in rows:
            print(f"{book_id}. {title} | {author} | {category}")
    else:
        print("No books found.")


def search_books(cursor: sqlite3.Cursor, by_author: bool = False) -> None:
    if by_author:
        keyword = input("Enter an author keyword: ").strip()
        query = "SELECT bookId, title, author, price FROM book WHERE author LIKE ? ORDER BY title"
    else:
        keyword = input("Enter a title keyword: ").strip()
        query = "SELECT bookId, title, author, price FROM book WHERE title LIKE ? ORDER BY title"

    cursor.execute(query, (f"%{keyword}%",))
    rows = cursor.fetchall()
    print_divider()
    print("Matching books")
    if rows:
        for book_id, title, author, price in rows:
            print(f"{book_id}. {title} | {author} | ${price:.2f}")
    else:
        print("No books found.")


def read_price(prompt: str) -> float:
    price = float(input(prompt))
    if not math.isfinite(price) or price < 0:
        raise ValueError("Enter a nonnegative price.")
    return price


def add_book(cursor: sqlite3.Cursor) -> None:
    try:
        category_id = int(input("Enter category id: ").strip())
        title = input("Enter title: ").strip()
        author = input("Enter author: ").strip()
        isbn = input("Enter ISBN: ").strip()
        price = read_price("Enter price: ")
        image = input("Enter image filename: ").strip()
        read_now = int(input("Enter readNow (0 or 1): ").strip())

        if not all((title, author, isbn, image)):
            print("Title, author, ISBN and image filename are required.")
            return

        cursor.execute(
            """
            INSERT INTO book (categoryId, title, author, isbn, price, image, readNow)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (category_id, title, author, isbn, price, image, read_now)
        )

        print_divider()
        print("Book added.")

    except ValueError:
        print_divider()
        print("Invalid input.")
    except sqlite3.IntegrityError as error:
        print_divider()
        print("Database error:", error)


def update_price(cursor: sqlite3.Cursor) -> None:
    try:
        book_id = int(input("Enter book id: ").strip())
        new_price = read_price("Enter the new price: ")

        cursor.execute(
            "UPDATE book SET price = ? WHERE bookId = ?",
            (new_price, book_id)
        )

        print_divider()
        if cursor.rowcount == 0:
            print("No book found.")
        else:
            print("Price updated.")

    except ValueError:
        print_divider()
        print("Invalid input.")


def delete_book(cursor: sqlite3.Cursor) -> None:
    try:
        book_id = int(input("Enter book id to delete: ").strip())

        cursor.execute(
            "DELETE FROM book WHERE bookId = ?",
            (book_id,)
        )

        print_divider()
        if cursor.rowcount == 0:
            print("No book found.")
        else:
            print("Book deleted.")

    except ValueError:
        print_divider()
        print("Invalid input.")


def main() -> None:
    with sqlite3.connect(DB_NAME, isolation_level=None) as connection:
        connection.execute("PRAGMA foreign_keys = ON")
        cursor = connection.cursor()

        welcome_screen()

        while True:
            print_menu()
            choice = input("\nChoose an option: ").strip()

            if choice == "1":
                view_categories(cursor)
                pause()
            elif choice == "2":
                view_books(cursor)
                pause()
            elif choice == "3":
                view_books_in_category(cursor)
                pause()
            elif choice == "4":
                search_books(cursor)
                pause()
            elif choice == "5":
                add_book(cursor)
                pause()
            elif choice == "6":
                update_price(cursor)
                pause()
            elif choice == "7":
                delete_book(cursor)
                pause()
            elif choice == "9":
                search_books(cursor, by_author=True)
                pause()
            elif choice == "8":
                print_divider()
                print("Goodbye!")
                break
            else:
                print_divider()
                print("Invalid option. Try again.")
                pause()


if __name__ == "__main__":
    main()
