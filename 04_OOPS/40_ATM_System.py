# Day 40 - OOPs Final Practice - ATM Machine
# Author: shakshi-codes-63
print("--- Day 40 - OOPs Final: ATM System ---")

class ATM:
    def __init__(self, bank_name):
        self.bank_name = bank_name
        self.users = {}  # PIN : {name, balance}

    def create_account(self, name, pin, balance=0):
        self.users[pin] = {"name": name, "balance": balance}
        print(f"Account ban gaya! {name} (PIN: {pin}) - Balance: Rs. {balance}")

    def check_balance(self, pin):
        if pin in self.users:
            print(f"{self.users[pin]['name']} ka Balance: Rs. {self.users[pin]['balance']}")
        else:
            print("Galat PIN! Dobara try karo.")

    def deposit(self, pin, amount):
        if pin in self.users:
            self.users[pin]["balance"] += amount
            print(f"Rs. {amount} Jama ho gaya!")
            self.check_balance(pin)
        else:
            print("Galat PIN!")

    def withdraw(self, pin, amount):
        if pin in self.users:
            if self.users[pin]["balance"] >= amount:
                self.users[pin]["balance"] -= amount
                print(f"Rs. {amount} Nikal gaya!")
                self.check_balance(pin)
            else:
                print("Balance kam hai!")
        else:
            print("Galat PIN!")

# ATM banao
print("\n--- ATM Start ---")
atm = ATM("Shakshi Bank")

# Accounts banao
atm.create_account("Shakshi", 1234, 10000)
atm.create_account("Priya", 5678, 5000)

# Operations
print("\n--- Transactions ---")
atm.check_balance(1234)
atm.deposit(1234, 2000)
atm.withdraw(1234, 3000)
atm.withdraw(1234, 20000)  # Balance kam hai wala case
atm.check_balance(9999)  # Galat PIN wala case

# Extra Practice - Tumhara Task
print("\n--- Tumhara Task ka Example ---")
# Ek Mobile class banao jisme call(), charge() methods hon
class Mobile:
    def __init__(self, brand, battery=100):
        self.brand = brand
        self.battery = battery

    def call(self):
        self.battery -= 10
        print(f"{self.brand} se call ki! Battery: {self.battery}%")

    def charge(self):
        self.battery = 100
        print(f"{self.brand} full charge! Battery: 100%")

m = Mobile("Samsung")
m.call()
m.charge()

print("\n--- Day 40 Complete - OOPs Khatm! ---")
print("🎉 BADHAI HO! OOPs Phase Complete (Day 31-40)")
