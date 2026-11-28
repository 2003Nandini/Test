import requests
import sqlite3


# STEP 1: Fetch book information from API

def fetch_books():

    url = "https://openlibrary.org/search.json"

    params = {
        "q": "python programming",
        "limit": 10
    }

    try:
        response = requests.get(url, params=params, timeout=15)

        # Check whether the API request was successful
        response.raise_for_status()

        data = response.json()

        books = []

        for book in data.get("docs", []):

            title = book.get("title", "Unknown Title")

            authors = book.get("author_name", [])

            author = ", ".join(authors) if authors else "Unknown Author"

            publication_year = book.get("first_publish_year")

            books.append((title, author, publication_year))

        return books

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)
        return []

    except ValueError as error:
        print("Invalid JSON response:", error)
        return []


# STEP 2: Create SQLite database and table

def create_database():

    connection = sqlite3.connect("books.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            publication_year INTEGER
        )
    """)

    connection.commit()

    return connection


# STEP 3: Insert books into database

def insert_books(connection, books):

    cursor = connection.cursor()

    cursor.executemany("""
        INSERT INTO books (title, author, publication_year)
        VALUES (?, ?, ?)
    """, books)

    connection.commit()

    print("\nBooks inserted successfully!")


# STEP 4: Display books from database

def display_books(connection):

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM books
    """)

    records = cursor.fetchall()

    print("\n========== BOOK RECORDS ==========\n")

    for record in records:

        print("ID:", record[0])
        print("Title:", record[1])
        print("Author:", record[2])
        print("Publication Year:", record[3])
        print("--------------------------------")


# STEP 5: Main function

def main():

    print("Fetching books from Open Library API...")

    books = fetch_books()

    if not books:
        print("No books were fetched. Please check your internet connection.")
        return

    connection = create_database()

    try:
        insert_books(connection, books)

        display_books(connection)

    finally:
        connection.close()


if __name__ == "__main__":
    main()