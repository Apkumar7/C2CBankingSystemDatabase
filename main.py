from bank_functions import *

def user_menu(account_number):

    while True:
        print("\nUser Options")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            check_balance(account_number)

        elif choice == "2":
            amount = float(input("Enter deposit amount: "))
            deposit(account_number, amount)

        elif choice == "3":
            amount = float(input("Enter withdrawal amount: "))
            withdraw(account_number, amount)

        elif choice == "4":
            break

        else:
            print("Invalid option.")


def admin_menu():

    while True:
        print("\nAdmin Options")
        print("1. Open Account")
        print("2. Close Account")
        print("3. Modify Account")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            acc = int(input("Account number: "))
            pin = int(input("PIN: "))
            name = input("Name: ")
            balance = float(input("Starting balance: "))
            open_account(acc, pin, name, balance)

        elif choice == "2":
            acc = int(input("Account number to close: "))
            close_account(acc)

        elif choice == "3":
            acc = int(input("Account number: "))
            name = input("New name: ")
            modify_account(acc, name)

        elif choice == "4":
            break

        else:
            print("Invalid option.")


def main():

    print("Welcome to the Bank System")

    while True:
        print("\nLogin Type")
        print("1. Account Holder")
        print("2. Administrator")
        print("3. Exit")

        role = input("Select option: ")

        if role == "1":

            account_number = int(input("Account number: "))
            pin = int(input("PIN: "))

            user = login(account_number, pin)

            if user:
                print(f"\nWelcome {user[2]}")
                user_menu(account_number)
            else:
                print("Invalid login.")

        elif role == "2":

            admin_password = input("Enter admin password: ")

            if admin_password == "admin123":
                admin_menu()
            else:
                print("Incorrect password.")

        elif role == "3":
            print("Goodbye.")
            break

        else:
            print("Invalid option.")


main()