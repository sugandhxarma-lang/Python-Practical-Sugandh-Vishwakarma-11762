# Name: Sugandh Vishwakarma
# Roll Number: 11762
# Unit: Unit 3
# Question Number: 3.1 - Multi-Account Banking Application

import re


class BankAccount:
    total_accounts = 0
    interest_rate = 4.5  # Annual interest rate in %

    def __init__(self, account_number: str, holder_name: str, initial_balance: float = 0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Invalid account number. Must be 8 to 12 digits.")
        self._account_number = account_number
        self.holder_name = holder_name
        self.__balance = max(0.0, float(initial_balance))
        self.history = [f"Account opened with balance: Rs. {self.__balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(acc_no: str) -> bool:
        return bool(re.fullmatch(r"\d{8,12}", str(acc_no)))

    @classmethod
    def update_interest_rate(cls, new_rate: float):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = float(new_rate)

    def get_balance(self) -> float:
        return self.__balance

    def deposit(self, amount: float):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False
        self.__balance += amount
        self.history.append(f"Deposited: Rs. {amount:.2f} | Balance: Rs. {self.__balance:.2f}")
        print(f"Deposited Rs. {amount:.2f} successfully.")
        return True

    def withdraw(self, amount: float):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.__balance:
            print("Overdraft protection: Insufficient balance!")
            return False
        self.__balance -= amount
        self.history.append(f"Withdrew: Rs. {amount:.2f} | Balance: Rs. {self.__balance:.2f}")
        print(f"Withdrew Rs. {amount:.2f} successfully.")
        return True

    def transfer(self, target_account, amount: float):
        if not isinstance(target_account, BankAccount):
            print("Invalid target account.")
            return False
        if amount <= 0 or amount > self.__balance:
            print("Transfer failed: Invalid amount or insufficient funds.")
            return False
        self.__balance -= amount
        target_account.__balance += amount
        self.history.append(f"Transferred Rs. {amount:.2f} to {target_account._account_number} | Balance: Rs. {self.__balance:.2f}")
        target_account.history.append(f"Received Rs. {amount:.2f} from {self._account_number} | Balance: Rs. {target_account.__balance:.2f}")
        print(f"Transferred Rs. {amount:.2f} to {target_account.holder_name} ({target_account._account_number}).")
        return True

    def display_details(self):
        print(f"\nAccount No: {self._account_number} | Holder: {self.holder_name} | Balance: Rs. {self.__balance:.2f}")
        print(f"Bank Interest Rate: {BankAccount.interest_rate}%")
        print("Transaction History:")
        for entry in self.history:
            print(f"  - {entry}")


def main():
    accounts = {}

    while True:
        print("\n=== Multi-Account Banking System ===")
        print(f"Total Accounts: {BankAccount.total_accounts} | Interest Rate: {BankAccount.interest_rate}%")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer Between Accounts")
        print("5. View Account Details & History")
        print("6. Update Bank Interest Rate")
        print("0. Exit")

        choice = input("Enter choice: ").strip()
        if choice == "0":
            print("Exiting banking system. Goodbye!")
            break
        elif choice == "1":
            acc_no = input("Enter account number (8-12 digits): ").strip()
            if acc_no in accounts:
                print("Account number already exists.")
                continue
            name = input("Enter account holder name: ").strip()
            try:
                bal = float(input("Enter initial balance: "))
                accounts[acc_no] = BankAccount(acc_no, name, bal)
                print("Account created successfully.")
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == "2":
            acc_no = input("Enter account number: ").strip()
            if acc_no not in accounts:
                print("Account not found.")
                continue
            try:
                amt = float(input("Enter deposit amount: "))
                accounts[acc_no].deposit(amt)
            except ValueError:
                print("Invalid amount.")
        elif choice == "3":
            acc_no = input("Enter account number: ").strip()
            if acc_no not in accounts:
                print("Account not found.")
                continue
            try:
                amt = float(input("Enter withdrawal amount: "))
                accounts[acc_no].withdraw(amt)
            except ValueError:
                print("Invalid amount.")
        elif choice == "4":
            src = input("Enter source account number: ").strip()
            dst = input("Enter destination account number: ").strip()
            if src not in accounts or dst not in accounts:
                print("One or both accounts not found.")
                continue
            try:
                amt = float(input("Enter transfer amount: "))
                accounts[src].transfer(accounts[dst], amt)
            except ValueError:
                print("Invalid amount.")
        elif choice == "5":
            acc_no = input("Enter account number: ").strip()
            if acc_no in accounts:
                accounts[acc_no].display_details()
            else:
                print("Account not found.")
        elif choice == "6":
            try:
                rate = float(input("Enter new bank interest rate (%): "))
                BankAccount.update_interest_rate(rate)
                print(f"Interest rate updated to {BankAccount.interest_rate}%.")
            except ValueError as e:
                print(f"Error: {e}")
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
