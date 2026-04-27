
from account import account_data

def display_balance():
    print("\n" + "=" * 35)
    print("        ACCOUNT BALANCE")
    print("=" * 35)
    print(f"  Available Balance: Rs. {account_data['balance']:.2f}")
    print("=" * 35)
