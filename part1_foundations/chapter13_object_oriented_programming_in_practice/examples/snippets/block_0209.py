class Account:
    def __init__(self, balance_cents=0):
        self._balance = 0
        self.balance_cents = balance_cents      # goes through the setter

    @property
    def balance_cents(self):
        return self._balance

    @balance_cents.setter
    def balance_cents(self, value):
        if not isinstance(value, int):
            raise TypeError("balance must be an integer number of cents")
        if value < 0:
            raise ValueError("balance cannot be negative")
        self._balance = value


acct = Account(1000)
acct.balance_cents = 2500
print(acct.balance_cents)     # 2500
acct.balance_cents = -5       # ValueError: balance cannot be negative
