class Phone:
    def __init__(self, brand, price, owner):
        self.brand = brand
        self.price = price
        self.owner = owner

    def send_sms(self, number, text):
        return f"[{self.brand}] to {number}: {text}"

    def discount(self, percent):
        self.price = round(self.price * (1 - percent / 100))


my_phone = Phone("Apple", 100_000, "Jawad Jisan")
print(my_phone.owner, my_phone.price)
print(my_phone.send_sms("01700-000000", "new phone!"))
print(Phone.send_sms(my_phone, "01800-000000", "same call, explicit self"))

my_phone.discount(10)
print(my_phone.price)
print(my_phone)                              # default repr: not pretty yet
print(isinstance(my_phone, Phone), vars(my_phone))

callback = my_phone.send_sms                 # a bound method keeps its object
print(callback("999", "no bind() needed"))
