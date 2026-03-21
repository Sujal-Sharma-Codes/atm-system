import json

# Load data from file
def load_data():
    try:
        with open("users.json", "r") as file:
            return json.load(file)
    except:
        return {}

# Save data to file
def save_data(users):
    with open("users.json", "w") as file:
        json.dump(users, file, indent=4)

# Load users
users = load_data()
import time

# Dictionary to store user details
users = {}

# Create new account
def create_account():
    print("\n--- CREATE NEW ACCOUNT ---")
    
    name = input("Enter your name: ")
    mobile = input("Enter your 10-digit mobile number: ")

    # Validate mobile number
    if not mobile.isdigit():
        print("Mobile number must contain only digits")
        return
    elif len(mobile) < 10:
        print("Mobile number is too short, it must be exactly 10 digits")
        return
    elif len(mobile) > 10:
        print("Mobile number is too long, it must be exactly 10 digits")
        return

    pin = input("Create a 4-digit PIN: ")

    # Validate PIN
    if not pin.isdigit():
        print("PIN must contain only digits")
        return
    elif len(pin) < 4:
        print("PIN is too short. It must be exactly 4 digits")
        return
    elif len(pin) > 4:
        print("PIN is too long. It must be exactly 4 digits")
        return

    # Store user data
    users[mobile] = {
        "name": name,
        "pin": pin,
        "balance": 0.0
    }

    print(f"Account created successfully for {name}!")


# Login
def login():
    print("\n--- LOGIN ---")

    mobile = input("Enter registered mobile number: ")

    if mobile not in users:
        print("Account not found! Please create one first.")
        return

    pin = input("Enter your 4-digit PIN: ")

    if users[mobile]["pin"] == pin:
        print(f"Login successful! Welcome, {users[mobile]['name']}")
        atm_menu(mobile)
    else:
        print("Incorrect PIN!")


# ATM Menu
def atm_menu(mobile):
    while True:
        print("\n--- ATM MENU ---")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Change PIN")
        print("5. Logout")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            print(f"Your balance: ₹{users[mobile]['balance']:.2f}")

        elif choice == "2":
            amount = input("Enter amount to deposit: ")
            if amount.replace('.', '', 1).isdigit():
                users[mobile]['balance'] += float(amount)
                print(f"₹{amount} deposited successfully!")
            else:
                print("Invalid amount!")

        elif choice == "3":
            amount = input("Enter amount to withdraw: ")
            if amount.replace('.', '', 1).isdigit():
                amt = float(amount)
                if amt <= users[mobile]['balance']:
                    users[mobile]['balance'] -= amt
                    print(f"₹{amt} withdrawn successfully!")
                else:
                    print("Insufficient balance!")
            else:
                print("Invalid amount!")

        elif choice == "4":
            new_pin = input("Enter new 4-digit PIN: ")
            if new_pin.isdigit() and len(new_pin) == 4:
                users[mobile]['pin'] = new_pin
                print("PIN changed successfully!")
            else:
                print("Invalid PIN format!")

        elif choice == "5":
            print("Logging out...")
            time.sleep(1)
            break

        else:
            print("Invalid choice! Please enter a number from 1 to 5.")


# Main function
def main():
    while True:
        print("\n===== WELCOME TO PYTHON ATM =====")
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            create_account()
        elif choice == "2":
            login()
        elif choice == "3":
            print("Thank you for using Python ATM. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


# Run program
main()

