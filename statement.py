

from account import account_data

def show_statement():
    print("\n" + "=" * 55)
    print("              TRANSACTION STATEMENT")
    print("=" * 55)

    transactions = account_data["transactions"]

    if not transactions:
        print("  No transactions found.")
    else:
        print(f"  {'#':<4} {'Type':<12} {'Amount':>12} {'Balance After':>14} {'Date'}")
        print("-" * 55)

        for i, t in enumerate(transactions, start=1):
            print(
                f"  {i:<4} {t['type']:<12} "
                f"Rs.{t['amount']:>9.2f}  "
                f"Rs.{t['balance_after']:>10.2f}  "
                f"{t['date']}"
            )

    print("=" * 55)
    print(f"  Total Transactions: {len(transactions)}")
    print(f"  Current Balance   : Rs. {account_data['balance']:.2f}")
    print("=" * 55)
