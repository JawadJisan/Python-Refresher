class Phone:
    manufactured = "China"

    def __init__(self,brand,price,owner): #constructor 
        self.owner = owner
        self.brand = brand
        self.price = price
    
    def sendSms(self, phone, sms):
        print(f'Sendign to: {phone} {sms}')

myPhone = Phone("Apple",100000,"Jawad Jisan")
print(myPhone.owner)
myPhone.sendSms(myPhone.brand,"Sending SMS")