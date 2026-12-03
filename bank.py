class BankAccount:
    def __init__(self,name, phone, balance=0.00):
        self.name =name
        self.phone = phone
        self.balance = balance


    def deposit(self,amount):
        if amount >=0:
            self.balance += amount
            print(f"Successful deposit {amount:.2f} to {self.name} account.")

        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"withdraw {amount:.2f} from {self.name} account.")

        else:
            print("Invalid withdraw amount or Insufficient balance")

    def get_balance(self):
        return f"{self.name}'s current balance: {self.balance:.2f}"


account1 = BankAccount("Ram Thapa", "9867564532", 500)
account2 = BankAccount("Shyam Rana", "9767550765", 1000)

account1.deposit(200)
account1.withdraw(1000)
print(account1.get_balance())


account2.deposit(100)
account2.withdraw(500)
print(account2.get_balance())






