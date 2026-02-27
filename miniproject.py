class BankAccount:
    def __init__(self, account_number, name, balance=0):
        self.account_number = account_number
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= self.balance and amount > 0:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.")
        else:
            print("Insufficient balance or invalid amount.")

    def check_balance(self):
        print(f"Current Balance: ₹{self.balance}")

    def display_details(self):
        print("\n--- Account Details ---")
        print(f"Account Number : {self.account_number}")
        print(f"Account Holder : {self.name}")
        print(f"Balance        : ₹{self.balance}")


# Main Program
account = None

while True:
    print("\n===== BANK MENU =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Account Details")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        acc_no = input("Enter Account Number: ")
        name = input("Enter Account Holder Name: ")
        account = BankAccount(acc_no, name)
        print("Account created successfully.")

    elif choice == "2":
        if account:
            amount = float(input("Enter deposit amount: "))
            account.deposit(amount)
        else:
            print("Please create an account first.")

    elif choice == "3":
        if account:
            amount = float(input("Enter withdrawal amount: "))
            account.withdraw(amount)
        else:
            print("Please create an account first.")

    elif choice == "4":
        if account:
            account.check_balance()
        else:
            print("Please create an account first.")

    elif choice == "5":
        if account:
            account.display_details()
        else:
            print("Please create an account first.")

    elif choice == "6":
        print("Thank you for using the Bank Application.")
        break

    else:
        print("Invalid choice. Try again.")
