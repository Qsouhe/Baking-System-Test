from random import randint


class Client:

    def __init__(self, name, deposit):
        self.account = {
            "account_number": randint(10000, 99999),
            "name": name,
            "holdings": deposit,
        }

    def withdraw(self, amount: int) -> tuple[bool, str]:
        if self.account["holdings"] >= amount:
            self.account["holdings"] -= amount
            return True, f"Se retiraron {amount} de tu saldo. Saldo actual: {self.account['holdings']}"
        return False, f"Fondos insuficientes. Saldo actual: {self.account['holdings']}"

    def deposit(self, amount: int) -> tuple[bool, str]:
        self.account["holdings"] += amount
        return True, f"Se depositaron {amount} en tu cuenta. Saldo actual: {self.account['holdings']}"

    def get_balance(self) -> int:
        return self.account["holdings"]
