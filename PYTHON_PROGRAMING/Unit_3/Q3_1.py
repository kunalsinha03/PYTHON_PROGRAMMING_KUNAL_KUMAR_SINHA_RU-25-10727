# Name: Kunal Kumar Sinha
# Roll Number: RU-25-10727
# Unit: 3
# Question: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 5

    def __init__(self, acc_no, name, balance):
        self._account_no = acc_no
        self.name = name
        self.__balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited: " + str(amount))
            print("Deposit Successful")
        else:
            print("Invalid Amount")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal Successful")
        else:
            print("Insufficient Balance")

    def transfer(self, other, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transferred: " + str(amount))
            other.history.append("Received: " + str(amount))
            print("Transfer Successful")
        else:
            print("Transfer Failed")

    def display(self):
        print("Account Number:", self._account_no)
        print("Name:", self.name)
        print("Balance:", self.__balance)

    def show_history(self):
        print("Transaction History:", self.history)

    @classmethod
    def update_interest(cls, rate):
        cls.interest_rate = rate
        print("Interest Rate Updated:", rate)

    @staticmethod
    def validate_account(acc_no):
        return str(acc_no).isdigit() and len(str(acc_no)) == 10


accounts = {}

while True:
    print("\n===== BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Display Account")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        acc = input("Enter 10-digit account number: ")

        if BankAccount.validate_account(acc) and acc not in accounts:
            name = input("Enter name: ")
            balance = float(input("Enter opening balance: "))

            if balance < 0:
                print("Invalid balance")
                continue

            accounts[acc] = BankAccount(acc, name, balance)
            print("Account Created Successfully")
        else:
            print("Invalid or Existing Account Number")

    elif choice == "2":
        acc = input("Enter account number: ")

        if acc in accounts:
            amount = float(input("Enter amount: "))
            accounts[acc].deposit(amount)
        else:
            print("Account Not Found")

    elif choice == "3":
        acc = input("Enter account number: ")

        if acc in accounts:
            amount = float(input("Enter amount: "))
            accounts[acc].withdraw(amount)
        else:
            print("Account Not Found")

    elif choice == "4":
        acc1 = input("Enter sender account: ")
        acc2 = input("Enter receiver account: ")

        if acc1 in accounts and acc2 in accounts and acc1 != acc2:
            amount = float(input("Enter amount: "))
            accounts[acc1].transfer(accounts[acc2], amount)
        else:
            print("Invalid Accounts")

    elif choice == "5":
        acc = input("Enter account number: ")

        if acc in accounts:
            accounts[acc].display()
        else:
            print("Account Not Found")

    elif choice == "6":
        acc = input("Enter account number: ")

        if acc in accounts:
            accounts[acc].show_history()
        else:
            print("Account Not Found")

    elif choice == "7":
        rate = float(input("Enter new interest rate: "))
        BankAccount.update_interest(rate)

    elif choice == "8":
        print("Total Accounts:", BankAccount.total_accounts)

    elif choice == "0":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")