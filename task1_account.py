
class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

    def get_balance(self):
        return self._balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print(f"Счёт пополнен на {amount}")
        else:
            print("Сумма должна быть больше нуля")

    def withdraw(self, amount):
        if amount <= 0:
            print("Сумма должна быть больше нуля")
        elif amount > self._balance:
            print("Недостаточно средств")
        else:
            self._balance -= amount
            print(f"Снято со счёта: {amount}")

    def __str__(self):
        return f"Владелец: {self.owner}, Баланс: {self._balance}"


account = Account("Naimjon", 1000)

account.deposit(500)
account.withdraw(200)

print(account)
print("Баланс:", account.get_balance())
