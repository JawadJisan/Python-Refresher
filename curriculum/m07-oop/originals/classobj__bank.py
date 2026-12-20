class Bank:
    def __init__(self,balance):
        self.balance = balance
        self.minWithdraw = 100
        self.maxWithdraw = 100000
    
    def getBalance(self):
        return self.balance
    
    def deposite(self,amount):
        if amount > 0:
            self.balance += amount
    
    def withdraw(self,amount):
        if amount < self.minWithdraw:
            print("you cannot withdraw below minimum abount")
        elif amount > self.maxWithdraw:
            print("ato borolox howa jabe na")
        else:
            self.balance -= amount
            print (f'Here is ypur money: {amount}')
            print (f'your balance after withdraw: {self.getBalance()}')
        
dbbl = Bank(10000)
dbbl.withdraw(25)
dbbl.withdraw(500)
dbbl.deposite(1000)
