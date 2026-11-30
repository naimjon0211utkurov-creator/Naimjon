
from task1_account import Account


class SavingsAccount(Account):
    def __init__(self, owner, balance):
        super().__init__(owner, balance)

    def add_interest(self):
        interest = self._balance * 0.05
        self._balance += interest
        print(f"Начислено 5%: {interest:.2f}")


# Обычный счёт
account = Account("Naimjon", 1000)
account.deposit(500)

print(account)


# Накопительный счёт
savings = SavingsAccount("Naimjon", 2000)

savings.deposit(1000)
savings.add_interest()

print(savings)
print("Баланс:", savings.get_balance())
