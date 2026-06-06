class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def get_balance(self):
        return self.balance

    def get_owner(self):
        return self.owner


if __name__ == "__main__":
    ken = BankAccount("Kenneth", 50000000)
    print(f"Owner: {ken.get_owner()}, Balance: {ken.get_balance()}")