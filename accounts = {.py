accounts = {
    100001: ["1234", 1500, "Shamaika Dakolta", 23],
    100002: ["2345", 5000, "Heshmia Mariatyat", 18],
    100003: ["3456", 750, "Regina Johnson", 21],
    100004: ["4567", 1250, "Nallia Poliase Erison", 20],
    100005: ["5678", 500, "Winshyn Mnviatka", 18],
    100006: ["6789", 675, "Alianna Forias", 25],
    100007: ["7890", 1000, "Justine Skye Folfillia", 19],
    100008: ["8901", 825, "Angelica Mason Minagara", 21],
    100009: ["9012", 1450, "Venice Anghelia"],
    100010: ["0123", 1275, "Hannah Angelie Marin"]
}

maxAttempts = 3

def welcome_page():
    choice = -1
    while choice != 3:
        print("\n=== 🏦 Welcome to Python ATM ===")
        print("1. Register Account")
        print("2. Login")
        print("3. Exit")
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("❌ Please enter a number only.")
            continue

        match choice:
            case 1:
                registration_page()
            case 2:
                login()
            case 3:
                print("\n✅ Thank you for using the ATM. Goodbye!\n")
            case _:
                print("\n❌ Invalid choice, try again.")


# ----------------------------
# REGISTER NEW ACCOUNT
# ----------------------------
def registration_page():
    print("\n=== 📝 ATM Registration Page ===")
    print("Instructions:")
    print("- Account Number must be 6 digits")
    print("- PIN must be 4 digits")
    print("- Initial balance must be a number")
    print("- Age must be a number\n")

    acc_no = input("Enter new Account Number (6 digits): ").strip()
    if not acc_no.isdigit() or len(acc_no) != 6:
        print("❌ Account number must be 6 digits.\n")
        return
    if acc_no in accounts:
        print("❌ Account number already exists.\n")
        return

    pin = input("Enter new PIN (4 digits): ").strip()
    if not pin.isdigit() or len(pin) != 4:
        print("❌ PIN must be 4 digits.\n")
        return

    first_name = input("Enter First Name: ").strip()
    surname = input("Enter Surname: ").strip()

    age_input = input("Enter your age: ").strip()
    if not age_input.isdigit():
        print("❌ Age must be a number.\n")
        return
    age = int(age_input)

    balance_input = input("Enter initial balance: ").strip()
    if not balance_input.isdigit():
        print("❌ Initial balance must be a number.\n")
        return
    balance = int(balance_input)

    accounts[acc_no] = [pin, balance, first_name, surname, age]
    print(f"\n✅ Registration successful! Welcome, {first_name} {surname}.")
    print(f"Account No.: {acc_no} | Initial Balance: ₱{balance}\n")


# ----------------------------
# LOGIN SYSTEM
# ----------------------------
def login():
    print("\n=== 🔐 Login Page ===")
    attempts = 0
    while attempts < maxAttempts:
        acc_no = input("Enter Account Number (6 digits): ").strip()
        pin = input("Enter PIN (4 digits): ").strip()

        if acc_no in accounts and accounts[acc_no][0] == pin:
            print(f"\n✅ Login successful! Welcome, {accounts[acc_no][2]} {accounts[acc_no][3]}.\n")
            login_successful(acc_no)
            return
        else:
            attempts += 1
            print(f"❌ Incorrect credentials. Attempts left: {maxAttempts - attempts}\n")

    print("🚫 Too many failed attempts. Returning to main menu.\n")


# ----------------------------
# LOGIN SUCCESS MENU
# ----------------------------
def login_successful(acc_no):
    choice = -1
    while choice != 7:
        print("\n=== 🏧 ATM Menu ===")
        print("1. My Profile")
        print("2. Check Balance")
        print("3. Withdraw")
        print("4. Deposit")
        print("5. Change PIN")
        print("6. Pay Bills")
        print("7. Logout / Back to Main Menu")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("❌ Enter a valid number.")
            continue

        match choice:
            case 1:
                my_profile(acc_no)
            case 2:
                check_balance(acc_no)
            case 3:
                withdraw(acc_no)
            case 4:
                deposit(acc_no)
            case 5:
                change_pin(acc_no)
            case 6:
                pay_bills(acc_no)
            case 7:
                print("\nLogging out...\n")
                return
            case _:
                print("❌ Invalid choice.")


# ----------------------------
# PROFILE
# ----------------------------
def my_profile(acc_no):
    print("\n--- My Profile ---")
    print("Name:", accounts[acc_no][2], accounts[acc_no][3])
    print("Age:", accounts[acc_no][4])
    print("Balance: ₱", accounts[acc_no][1])


# ----------------------------
# CHECK BALANCE
# ----------------------------
def check_balance(acc_no):
    print(f"\n💰 Current Balance: ₱{accounts[acc_no][1]}")


# ----------------------------
# WITHDRAW
# ----------------------------
def withdraw(acc_no):
    print("\n--- Withdraw Money ---")
    amount_input = input("Enter amount to withdraw: ").strip()
    if not amount_input.isdigit():
        print("❌ Amount must be a number.\n")
        return
    amount = int(amount_input)
    if amount <= 0:
        print("❌ Withdrawal must be greater than 0.\n")
        return
    if amount > accounts[acc_no][1]:
        print("❌ Insufficient balance.\n")
        return

    accounts[acc_no][1] -= amount
    print(f"✅ Withdraw successful. New Balance: ₱{accounts[acc_no][1]}")


# ----------------------------
# DEPOSIT
# ----------------------------
def deposit(acc_no):
    print("\n--- Deposit Money ---")
    amount_input = input("Enter amount to deposit: ").strip()
    if not amount_input.isdigit():
        print("❌ Amount must be a number.\n")
        return
    amount = int(amount_input)
    if amount <= 0:
        print("❌ Deposit must be positive.\n")
        return

    accounts[acc_no][1] += amount
    print(f"✅ Deposit successful. New Balance: ₱{accounts[acc_no][1]}")


# ----------------------------
# CHANGE PIN
# ----------------------------
def change_pin(acc_no):
    print("\n--- Change PIN ---")
    old_pin = input("Enter old PIN: ").strip()
    if old_pin != accounts[acc_no][0]:
        print("❌ Old PIN incorrect.\n")
        return
    new_pin = input("Enter new PIN (4 digits): ").strip()
    confirm_pin = input("Confirm new PIN: ").strip()
    if new_pin != confirm_pin:
        print("❌ PINs did not match.\n")
        return
    if not new_pin.isdigit() or len(new_pin) != 4:
        print("❌ PIN must be 4 digits.\n")
        return
    accounts[acc_no][0] = new_pin
    print("✅ PIN changed successfully.\n")


# ----------------------------
# PAY BILLS
# ----------------------------
def pay_bills(acc_no):
    choice = -1
    while choice != 5:
        print("\n=== Pay Bills ===")
        print("1. PLDT")
        print("2. ZANECO")
        print("3. Water")
        print("4. Shopping")
        print("5. Back to ATM Menu")
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("❌ Enter a valid number.")
            continue

        if choice in [1, 2, 3, 4]:
            bill_amount_input = input("Enter amount to pay: ").strip()
            if not bill_amount_input.isdigit():
                print("❌ Amount must be a number.")
                continue
            bill_amount = int(bill_amount_input)
            if bill_amount <= 0:
                print("❌ Amount must be positive.")
                continue
            if bill_amount > accounts[acc_no][1]:
                print("❌ Insufficient balance.\n")
                continue
            accounts[acc_no][1] -= bill_amount
            print(f"✅ Payment successful. New Balance: ₱{accounts[acc_no][1]}")
        elif choice == 5:
            return
        else:
            print("❌ Invalid choice.")


# =================
# PROGRAM START
# =================
welcome_page()
