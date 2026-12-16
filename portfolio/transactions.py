from database.db import get_connection


def get_current_quantity(stock_name):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            SUM(
                CASE
                    WHEN transaction_type = 'BUY' THEN quantity
                    WHEN transaction_type = 'SELL' THEN -quantity
                    ELSE 0
                END
            ) AS total
        FROM transactions
        WHERE LOWER(stock_name) = LOWER(?)
    """, (stock_name,))

    result = cursor.fetchone()
    connection.close()

    return result["total"] or 0


def add_transaction(stock_name, transaction_type, quantity, price, transaction_date):

    transaction_type = transaction_type.upper()

    if transaction_type not in ("BUY", "SELL"):
        return "Invalid transaction type!"

    if not stock_name.strip():
        return "Stock name is required!"

    if quantity <= 0 or price <= 0:
        return "Quantity and price must be positive!"

    if transaction_type == "SELL":
        available = get_current_quantity(stock_name)

        if quantity > available:
            return f"Insufficient holdings! You own only {available} shares."

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO transactions
        (stock_name, transaction_type, quantity, price, transaction_date)
        VALUES (?, ?, ?, ?, ?)
    """, (stock_name, transaction_type, quantity, price, transaction_date))

    connection.commit()
    connection.close()

    return "Transaction added successfully!"


def get_transactions():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM transactions ORDER BY id DESC")
    transactions = cursor.fetchall()

    connection.close()
    return transactions
