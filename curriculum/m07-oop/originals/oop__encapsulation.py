""" 
Public Attribute
Protected Attribute
Private Attribute (but we can access it by _ClassName then variableName like: _Bank__balance)

 """
# encapluation: hide implementation details
# access modifier: public, protected, private

class Bank:
    def __init__(self, holderName,initialDeposit):
        self.holderName = holderName # (public attribute)
        self._branch = "Moon Branch" # (protected (means to know by _ this attribute is protected for understand))
        # self.balance = initialDeposit # access by outsite
        self.__balance = initialDeposit # not access from outsite (private attribute)
    
    def deposit(self,amount):
        self.____balance += amount
    
    def getBalance(self):
        return self.__balance
    
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance = self.__balance - amount
            return amount
        else:
            return "Taka Ni"
        
    



rafsan = Bank("Rafsan",1000)
# print(rafsan.__balance)
print(rafsan.getBalance())
# print(dir(rafsan))
print(rafsan._Bank__balance)