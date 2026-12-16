
import sqlite3

def get_connection():
    connection = sqlite3.connect("stockwise.db")
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL DEFAULT 'user_1',
            stock_name TEXT NOT NULL,
            transaction_type TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,
            transaction_date TEXT NOT NULL
        )
    """)

    # Add user_id to an existing database if it is missing
    cursor.execute("PRAGMA table_info(transactions)")
    columns = [column["name"] for column in cursor.fetchall()]

    if "user_id" not in columns:
        cursor.execute("""
            ALTER TABLE transactions
            ADD COLUMN user_id TEXT NOT NULL DEFAULT 'user_1'
        """)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_table()
    print("Database updated successfully!")
