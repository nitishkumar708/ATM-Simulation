
CORRECT_PIN = "2546860"
MAX_ATTEMPTS = 10

def authenticate():
    print("\n" + "=" * 35)
    print("       WELCOME TO NitishBank ATM")
    print("=" * 35)

    attempts = 0

    while attempts < MAX_ATTEMPTS:
        pin = input("  Enter your PIN: ")

        if pin == CORRECT_PIN:
            print("  [✓] PIN Verified. Access Granted!\n")
            return True
        else:
            attempts += 1
            remaining = MAX_ATTEMPTS - attempts
            if remaining > 0:
                print(f"  [!] Wrong PIN. {remaining} attempt(s) left.")
            else:
                print("  [!] Too many failed attempts. Card blocked!")

    return False
