class Bank:
    def __init__(self,account_no,balance):
        self.account_no=account_no
        self.balance=balance
    def credit(self,amount):
        self.balance+=amount
        print(f"Rs{amount:.2f} credited to {self.account_no} Current Balance:Rs{self.getBalance():.2f}")
    def debit(self,amount):
        self.balance-=amount
        print(f"Rs{amount:.2f} debited from {self.account_no} Current Balance:Rs{self.getBalance():.2f}")
    def getBalance(self):
        return self.balance

if __name__=="__main__":
    account1=Bank("AB001",5000)
    print(f"Account No:{account1.account_no}\nBalance:Rs{account1.balance:.2f}")
    credited_amount = int(input("Enter amount to be credited:"))
    debited_amount = int(input("Enter amount to be debited:"))
    account1.credit(credited_amount)
    account1.debit(debited_amount)