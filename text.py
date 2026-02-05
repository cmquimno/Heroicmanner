match choice:
            case 1:
                print("\n--- Registration Page ---\n")
                registration_page()
            case 2:
                print("\n--- Login Page ---\n")
                login()
            case 3:
                print("\nExiting program...\n")
            case _:
                print("\nNot in the choices...\n")


def login():
    attempts = 0

    while attempts < MAX_ATTEMPTS:
        acc_no = input("Enter your Account Number (6 digits): ").strip()
        pin = input("Enter your PIN (4 digits): ").strip()

        # Input validation
        if not acc_no.isdigit() or len(acc_no) != 6:
            print("\n❌ Account number must be 6 digits.\n")
            continue

        if not pin.isdigit() or len(pin) != 4:
            print("\n❌ PIN must be 4 digits.\n")
            continue

        # Check credentials
        if acc_no in accounts and accounts[acc_no][0] == pin:
            print("\n✅ Found! Logging in...\n")
            login_successful(acc_no)
            return
        else:
            attempts += 1
            print("\n❌ Wrong account number or PIN.")
            print(f"Attempts left: {MAX_ATTEMPTS - attempts}\n")

    print("🚫 Too many failed attempts. Returning to main menu.\n")


def login_successful(acc_no):
    choice = -1

    while choice != 4:
        print("\n=== 🏧 ATM Menu ===")
        print("1. My Profile")
        print("2. Check Balance")
        print("3. Logout")
        print("4. Back to Main Menu")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("\n❌ Please enter a number only.\n")
            continue

        match choice:
            case 1:
                print("\n--- My Profile ---")
                print("Name:", accounts[acc_no][2])
                print("Age:", accounts[acc_no][3])
            case 2:
                print("\n--- Balance ---")
                print("Balance: ₱", accounts[acc_no][1])
            case 3:
                print("\nLogging out...\n")
                return
            case 4:
                print("\nBack to main menu...\n")
                return
            case _:
                print("\nNot in the choices...\n")


def registration_page():
    acc_no = input("Enter new Account Number (6 digits): ").strip()
    pin = input("Enter new PIN (4 digits): ").strip()
    name = input("Enter your name: ").strip()
    age = input("Enter your age: ").strip()

    # Validation
    if not acc_no.isdigit() or len(acc_no) != 6:
        print("\n❌ Account number must be 6 digits.\n")
        return

    if acc_no in accounts:
        print("\n❌ Account number already exists.\n")
        return

    if not pin.isdigit() or len(pin) != 4:
        print("\n❌ PIN must be 4 digits.\n")
        return

    if not age.isdigit():
        print("\n❌ Age must be a number.\n")
        return

    accounts[acc_no] = [pin, 0, name, int(age)]
    print("\n✅ Registration successful!")
    print("Your starting balance is ₱0\n")


# =================
# PROGRAM START
# =================
welcome_page()