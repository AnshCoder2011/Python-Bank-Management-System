import json
import random
import os
import time
from pathlib import Path
from colorama import Fore, init

init(autoreset=True)


# ================= BANK CLASS =================

class Bank:
    database = "data.json"

    def __init__(self):
        self.data = self.load_data()

    # Load data safely
    def load_data(self):
        if Path(self.database).exists():
            try:
                with open(self.database, "r") as fs:
                    return json.load(fs)
            except json.JSONDecodeError:
                return []
        else:
            with open(self.database, "w") as fs:
                json.dump([], fs)
            return []

    # Save data
    def update(self):
        with open(self.database, "w") as fs:
            json.dump(self.data, fs, indent=4)

    # Generate account number
    def generate_account_number(self):
        alpha = "".join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ", k=3))
        num = str(random.randint(100, 999))
        spchar = random.choice("!@#$%^&*")

        account_id = alpha + num + spchar
        account_list = list(account_id)
        random.shuffle(account_list)

        return "".join(account_list)

    # Find account helper
    def find_account(self, account, pin):
        for user in self.data:
            if user["account"] == account and user["pin"] == pin:
                return user
        return None

    # Create Account
    def create_account(self):
        info = {
            "name": input("Enter your Name: "),
            "age": int(input("Enter your Age: ")),
            "email": input("Enter your Email: "),
            "pin": input("Enter your 4 Digit Pin: "),
            "account": self.generate_account_number(),
            "balance": 0
        }

        if info["age"] < 18:
            print(Fore.RED + "❌ Age must be at least 18.")
            return

        if not info["pin"].isdigit() or len(info["pin"]) != 4:
            print(Fore.RED + "❌ Pin must be exactly 4 digits.")
            return

        self.data.append(info)
        self.update()

        print(Fore.GREEN + "\n✅ Account created successfully!\n")
        for key, value in info.items():
            print(f"{key} : {value}")

    # Deposit
    def deposit(self):
        account = input("Enter Account Number: ")
        pin = input("Enter PIN: ")

        user = self.find_account(account, pin)
        if user:
            amount = float(input("Enter amount to deposit: "))
            if amount > 0:
                user["balance"] += amount
                self.update()
                print(Fore.GREEN + f"✅ Deposited {amount}. New balance: {user['balance']}")
            else:
                print(Fore.RED + "❌ Invalid amount.")
        else:
            print(Fore.RED + "❌ Account not found.")

    # Withdraw
    def withdraw(self):
        account = input("Enter Account Number: ")
        pin = input("Enter PIN: ")

        user = self.find_account(account, pin)
        if user:
            amount = float(input("Enter amount to withdraw: "))
            if 0 < amount <= user["balance"]:
                user["balance"] -= amount
                self.update()
                print(Fore.GREEN + f"✅ Withdrawn {amount}. New balance: {user['balance']}")
            else:
                print(Fore.RED + "❌ Invalid or insufficient balance.")
        else:
            print(Fore.RED + "❌ Account not found.")

    # Check Details
    def check_details(self):
        account = input("Enter Account Number: ")
        pin = input("Enter PIN: ")

        user = self.find_account(account, pin)
        if user:
            print(Fore.CYAN + "\n📄 Account Details:\n")
            for key, value in user.items():
                print(f"{key} : {value}")
        else:
            print(Fore.RED + "❌ Account not found.")

    # Update Info
    def update_info(self):
        account = input("Enter Account Number: ")
        pin = input("Enter PIN: ")

        user = self.find_account(account, pin)
        if user:
            print("Leave blank to keep old value.\n")

            user["name"] = input(f"Name ({user['name']}): ") or user["name"]
            user["age"] = int(input(f"Age ({user['age']}): ") or user["age"])
            user["email"] = input(f"Email ({user['email']}): ") or user["email"]

            self.update()
            print(Fore.GREEN + "✅ Account updated.")
        else:
            print(Fore.RED + "❌ Account not found.")

    # Delete
    def delete_account(self):
        account = input("Enter Account Number: ")
        pin = input("Enter PIN: ")

        user = self.find_account(account, pin)
        if user:
            self.data.remove(user)
            self.update()
            print(Fore.GREEN + "✅ Account deleted.")
        else:
            print(Fore.RED + "❌ Account not found.")

    # Check Balance
    def check_balance(self):
        account = input("Enter Account Number: ")
        pin = input("Enter PIN: ")

        user = self.find_account(account, pin)
        if user:
            print(Fore.GREEN + f"💰 Current Balance: {user['balance']}")
        else:
            print(Fore.RED + "❌ Account not found.")


# ================= UI =================

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def header():
    print(Fore.CYAN + "=" * 65)
    print(Fore.YELLOW + "🏦  PYTHON ANSH BANK MANAGEMENT SYSTEM  🏦".center(65))
    print(Fore.CYAN + "=" * 65)


def menu():
    print(Fore.GREEN + "\nSelect an Option:\n")
    print("  1️⃣  Create Account")
    print("  2️⃣  Deposit")
    print("  3️⃣  Withdraw")
    print("  4️⃣  Check Details")
    print("  5️⃣  Update Info")
    print("  6️⃣  Delete Account")
    print("  7️⃣  Check Balance")
    print("  0️⃣  Exit")
    print(Fore.CYAN + "\n" + "=" * 65)


# ================= RUN =================

if __name__ == "__main__":
    bank = Bank()

    while True:
        clear()
        header()
        menu()

        try:
            choice = int(input(Fore.MAGENTA + "\n👉 Enter choice: "))
        except ValueError:
            print(Fore.RED + "❌ Enter valid number.")
            time.sleep(2)
            continue

        clear()
        header()

        if choice == 1:
            bank.create_account()
        elif choice == 2:
            bank.deposit()
        elif choice == 3:
            bank.withdraw()
        elif choice == 4:
            bank.check_details()
        elif choice == 5:
            bank.update_info()
        elif choice == 6:
            bank.delete_account()
        elif choice == 7:
            bank.check_balance()
        elif choice == 0:
            print(Fore.YELLOW + "\n🙏 Thank you for using Ansh Bank System!")
            break
        else:
            print(Fore.RED + "❌ Invalid choice.")

        input(Fore.CYAN + "\nPress Enter to continue...")
