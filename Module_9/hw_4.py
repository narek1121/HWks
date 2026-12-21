class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount

    def get_balance(self):
        return self.__balance

acc = BankAccount("Anna", 100)
acc.deposit(50)
acc.withdraw(30)
acc.withdraw(999)   # недостаточно средств — баланс не меняется
print(acc.get_balance())
