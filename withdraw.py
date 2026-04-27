
from account import account_data
from datetime import datetime

def withdraw_money():
    print("\n" + "=" * 35)
    print("         WITHDRAW MONEY")
    print("=" * 35)
    print(f"  Current Balance: Rs. {account_data['balance']:.2f}")

    try:
        amount = float(input("  Enter amount to withdraw: Rs. "))

        if amount <= 0:
            print("  [!] Amount must be greater than 0.")

        elif amount > account_data["balance"]:
            print("  [!] Insufficient balance!")

        elif amount % 100 != 0:
            print("  [!] Amount must be in multiples of 100.")

        else:
            account_data["balance"] -= amount
            transaction = {
                "type": "Withdrawal",
                "amount": amount,
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "balance_after": account_data["balance"]
            }
            account_data["transactions"].append(transaction)
            print(f"\n  [✓] Rs. {amount:.2f} withdrawn successfully!")
            print(f"  Remaining Balance: Rs. {account_data['balance']:.2f}")

    except ValueError:
        print("  [!] Invalid input. Please enter a valid number.")

    print("=" * 35)
