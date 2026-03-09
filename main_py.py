# main.py

import bankcore
import accounts


def main():

    print("Welcome to ABC Bank")

    while True:

        print("\nMain Menu")
        print("1. Create an account")
        print("2. Login to the account")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            name = input("Enter your name: ")
            password = input("Enter your password: ")

            bankcore.create_account(name, password)

        elif choice == "2":

            cid = input("Enter Customer ID: ")
            password = input("Enter password: ")

            if bankcore.login(cid, password):

                while True:

                    print("\nBanking Menu")
                    print("1. Check Balance")
                    print("2. Deposit Money")
                    print("3. Withdraw Money")
                    print("4. Logout")

                    option = input("Choose option: ")

                    if option == "1":

                        balance = accounts.check_balance(cid)
                        print("Your Balance:", balance)

                    elif option == "2":

                        amount = float(input("Enter amount to deposit: "))
                        accounts.deposit(cid, amount)

                    elif option == "3":

                        amount = float(input("Enter amount to withdraw: "))
                        accounts.withdraw(cid, amount)

                    elif option == "4":
                        print("Logged out successfully")
                        break

                    else:
                        print("Invalid option")

        elif choice == "3":
            print("Thank you for using ABC Bank")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()