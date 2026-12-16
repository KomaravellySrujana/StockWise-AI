
from portfolio.analytics import calculate_holdings
from portfolio.transactions import get_transactions


def get_portfolio_summary():

    holdings = calculate_holdings()
    transactions = get_transactions()

    return {
        "holdings": holdings,
        "total_transactions": len(transactions)
    }


if __name__ == "__main__":
    summary = get_portfolio_summary()
    print(summary)
