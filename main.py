
from auth import authenticate
from balance import display_balance
from withdraw import withdraw_money
from deposit import deposit_money
from statement import show_statement

def show_menu():
    print("\n" + "=" * 35)
    print("           ATM MAIN MENU")
    print("=" * 35)
    print("  1. Display Balance")
    print("  2. Withdraw Money")
    print("  3. Deposit Money")
    print("  4. Mini Statement")
    print("  5. Exit")
    print("=" * 35)

def main():
    # Step 1: Authenticate user
    if not authenticate():
        return

    # Step 2: Infinite loop menu
    while True:
        show_menu()
        choice = input("  Select an option (1-5): ").strip()

        if choice == "1":
            display_balance()

        elif choice == "2":
            withdraw_money()

        elif choice == "3":
            deposit_money()

        elif choice == "4":
            show_statement()

        elif choice == "5":
            print("\n  Thank you for using NitishBank ATM!")
            print("  Please collect your card. Goodbye!\n")
            break

        else:
            print("  [!] Invalid option. Please choose between 1-5.")

if __name__ == "__main__":
    main()
