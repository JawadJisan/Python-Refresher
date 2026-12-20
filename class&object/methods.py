def call():
    print("calling my future wife")
    return "call done"


class Phone:
    price = 1000
    color = "red"
    brand = "apple"
    features = ["camera","best phone","all rounder"]

    def call(self):
        print("calling one person")

    def sendSms(self, phone,sms):
        text = f'sending SMS to {phone} and mesage: {sms}'
        return text

myPhone = Phone()
print(myPhone.features)
myPhone.call()
SMS = myPhone.sendSms("apple","new phone recieved")
print(SMS)

class Calculator:
    brand = "casio"
    def add(self, num1, num2):
        return num1+num2
    def deduct(self, num1,num2):
        return num1-num2
    def multiply(self, num1,num2):
        return num1*num2
    def divide(self, num1,num2):
        return num1/num2

calculate = Calculator()
add = calculate.add(5,10)
print(add)
red = calculate.deduct(5,10)
print(red)
mul = calculate.multiply(5,10)
print(mul)
div = calculate.divide(50,10)
print(div)
