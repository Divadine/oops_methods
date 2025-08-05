class Bank():
    def __init__(self, balance):
        self.balance = balance
        
    def credit(self, amount):
        self.balance += amount
       
    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
        else:
            print('Insufficient balance')

    def getbalance(self):
        return self.balance
            

b = Bank(1000)
b.credit(100)
b.withdraw(600)
print('Current balance:', b.getbalance())
