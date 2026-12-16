from database.db import get_connection


def calculate_holdings():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT stock_name, transaction_type, quantity, price
        FROM transactions
        ORDER BY id ASC
    """)

    transactions = cursor.fetchall()
    connection.close()

    portfolio = {}

    for transaction in transactions:
        name = transaction["stock_name"]
        transaction_type = transaction["transaction_type"]
        quantity = transaction["quantity"]
        price = transaction["price"]

        if name not in portfolio:
            portfolio[name] = {
                "quantity": 0,
                "total_cost": 0.0
            }

        stock = portfolio[name]

        if transaction_type == "BUY":
            stock["quantity"] += quantity
            stock["total_cost"] += quantity * price

        elif transaction_type == "SELL":
            if stock["quantity"] > 0:
                average_price = stock["total_cost"] / stock["quantity"]
                stock["quantity"] -= quantity
                stock["total_cost"] -= average_price * quantity

    result = []

    for name, stock in portfolio.items():
        quantity = stock["quantity"]
        total_cost = stock["total_cost"]

        average_price = (
            total_cost / quantity if quantity > 0 else 0
        )

        result.append({
            "stock_name": name,
            "quantity": quantity,
            "total_invested": round(total_cost, 2),
            "average_price": round(average_price, 2)
        })

    return result
