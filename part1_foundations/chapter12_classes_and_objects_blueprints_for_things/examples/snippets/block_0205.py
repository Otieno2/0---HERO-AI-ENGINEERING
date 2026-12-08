class BankAccount:
    def __init__(self, owner, balance_cents=0):
        if balance_cents < 0:
            raise ValueError("opening balance cannot be negative")
        self.owner = owner
        self.balance_cents = balance_cents
        self.history = []

    def deposit(self, cents):
        if cents <= 0:
            raise ValueError("deposit must be positive")
        self.balance_cents += cents
        self.history.append(("deposit", cents))

    def withdraw(self, cents):
        if cents <= 0:
            raise ValueError("withdrawal must be positive")
        if cents > self.balance_cents:
            raise ValueError("insufficient funds")
        self.balance_cents -= cents
        self.history.append(("withdraw", cents))

    def __str__(self):
        return f"{self.owner}: {self.balance_cents // 100}.{self.balance_cents % 100:02d}"


acct = BankAccount("Amina", 10000)
acct.deposit(2500)
acct.withdraw(1200)
print(acct)              # Amina: 113.00
print(len(acct.history)) # 2
