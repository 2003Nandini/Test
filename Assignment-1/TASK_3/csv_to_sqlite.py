import csv
import sqlite3


# STEP 1: Read CSV file

def read_csv():

    contacts = []

    with open("sample_contacts.csv", "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            name = row["name"].strip()

            email = row["email"].strip().lower()

            # Skip records with missing values
            if not name or not email:

                print("Skipping incomplete record:", row)

                continue

            contacts.append((name, email))

    return contacts


# STEP 2: Create SQLite database

def create_database():

    connection = sqlite3.connect("contacts.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS contacts (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            email TEXT NOT NULL UNIQUE

        )
    """)

    connection.commit()

    return connection


# STEP 3: Insert CSV records into database

def insert_contacts(connection, contacts):

    cursor = connection.cursor()

    inserted = 0

    skipped = 0

    for name, email in contacts:

        try:

            cursor.execute("""
                INSERT INTO contacts (name, email)

                VALUES (?, ?)

            """, (name, email))

            inserted += 1

        except sqlite3.IntegrityError:

            print("Duplicate email skipped:", email)

            skipped += 1

    connection.commit()

    print("\nInserted records:", inserted)

    print("Duplicate records skipped:", skipped)


# STEP 4: Display database records

def display_contacts(connection):

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM contacts")

    records = cursor.fetchall()

    print("\n========== CONTACT RECORDS ==========\n")

    for record in records:

        print("ID:", record[0])

        print("Name:", record[1])

        print("Email:", record[2])

        print("--------------------------------")


# STEP 5: Main function

def main():

    print("Reading CSV file...")

    contacts = read_csv()

    connection = create_database()

    try:

        insert_contacts(connection, contacts)

        display_contacts(connection)

    finally:

        connection.close()


if __name__ == "__main__":

    main()