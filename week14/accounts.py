class SavingsAccount:
    def __init__(self, account_number, interest_rate, account_balance):
        self.account_number = account_number
        self.interest_rate = interest_rate
        self.account_balance = account_balance

class CD(SavingsAccount):
    def __init__(self, account_number, interest_rate, account_balance, account_maturity_rate):
        super.__init__(self, account_number, interest_rate, account_balance)
        self.account_maturity_rate = account_maturity_rate
