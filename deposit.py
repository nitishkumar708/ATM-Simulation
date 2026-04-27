
from account import account_data
from datetime import datetime

def deposit_money():
    print("\n" + "=" * 35)
    print("          DEPOSIT MONEY")
    print("=" * 35)
    print(f"  Current Balance: Rs. {account_data['balance']:.2f}")

    try:
        amount = float(input("  Enter amount to deposit: Rs. "))

        if amount <= 0:
            print("  [!] Amount must be greater than 0.")

        elif amount > 100000:
            print("  [!] Cannot deposit more than Rs. 1,00,000 at once.")

        else:
            account_data["balance"] += amount
            transaction = {
                "type": "Deposit",
                "amount": amount,
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "balance_after": account_data["balance"]
            }
            account_data["transactions"].append(transaction)
            print(f"\n  [✓] Rs. {amount:.2f} deposited successfully!")
            print(f"  Updated Balance: Rs. {account_data['balance']:.2f}")

    except ValueError:
        print("  [!] Invalid input. Please enter a valid number.")

    print("=" * 35)
