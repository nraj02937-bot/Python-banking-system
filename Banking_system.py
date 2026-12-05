class BankAccount:
    def __init__(self, account_number, holder_name, balance=0):
        self.account_number = account_number
        self.holder_name = holder_name
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be greater than 0!")
            return
        self.balance += amount
        self.transactions.append(f"Deposited: Rs.{amount}")
        print(f"Rs.{amount} deposited successfully. New Balance: Rs.{self.balance}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be greater than 0!")
            return
        if amount > self.balance:
            print("Insufficient Balance!")
            return
        self.balance -= amount
        self.transactions.append(f"Withdrawn: Rs.{amount}")
        print(f"Rs.{amount} withdrawn successfully. New Balance: Rs.{self.balance}")

    def show_history(self):
        print(f"\n--- Transaction History - {self.holder_name} ---")
        if not self.transactions:
            print("No transactions found.")
        else:
            for t in self.transactions:
                print(t)
        print(f"Current Balance: Rs.{self.balance}")

# Main Menu
account = BankAccount("12345", "Nishant Raj")

while True:
    print("\n1. Deposit | 2. Withdraw | 3. History | 4. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        amt = float(input("Enter amount to deposit: "))
        account.deposit(amt)
    elif choice == "2":
        amt = float(input("Enter amount to withdraw: "))
        account.withdraw(amt)
    elif choice == "3":
        account.show_history()
    elif choice == "4":
        print("Thank you! Goodbye.")
        break
    else:
        print("Invalid choice!")