import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    author TEXT
)
""")

conn.commit()


def add_book(name, author):
    cursor.execute("""
        INSERT INTO books (name, author)
        VALUES (?, ?)
    """, (name, author))
    conn.commit()

def get_books_by_author(author):
    cursor.execute("""
        SELECT *
        FROM books
        WHERE author = ?
        ORDER BY name ASC
    """, (author,))

    return cursor.fetchall()


if __name__ == "__main__":

    add_book("Eugene Onegin", "Pushkin")
    add_book("Ruslan and Ludmila", "Pushkin")
    add_book("Harry Potter", "Rowling")

    result = get_books_by_author("Pushkin")
    print(result)

    conn.close()