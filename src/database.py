import sqlite3
from pathlib import Path

# Database Path
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "library.db"


def connect():
    return sqlite3.connect(DB_PATH)


def create_table():
    connection = connect()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            isbn TEXT UNIQUE NOT NULL,
            category TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# -------------------------
# Add Book
# -------------------------
def add_book(title, author, isbn, category, status):

    connection = connect()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO books(title, author, isbn, category, status)
            VALUES (?, ?, ?, ?, ?)
        """, (title, author, isbn, category, status))

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()


# -------------------------
# View Books
# -------------------------
def get_books():

    connection = connect()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM books")

    books = cursor.fetchall()

    connection.close()

    return books


# -------------------------
# Update Book
# -------------------------
def update_book(book_id, title, author, isbn, category, status):

    connection = connect()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE books
        SET title=?,
            author=?,
            isbn=?,
            category=?,
            status=?
        WHERE id=?
    """, (
        title,
        author,
        isbn,
        category,
        status,
        book_id
    ))

    connection.commit()
    connection.close()


# -------------------------
# Delete Book
# -------------------------
def delete_book(book_id):

    connection = connect()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM books WHERE id=?",
        (book_id,)
    )

    connection.commit()
    connection.close()


# -------------------------
# Search Books
# -------------------------
def search_books(keyword):

    connection = connect()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM books
        WHERE title LIKE ?
        OR author LIKE ?
        OR isbn LIKE ?
    """, (
        f"%{keyword}%",
        f"%{keyword}%",
        f"%{keyword}%"
    ))

    books = cursor.fetchall()

    connection.close()

    return books


create_table()