# class attribute
class Shop:
    cart = [] # class attribute (shared to all)
    def __init__(self, buyer):
        self.buyer = buyer
    
    def addToCart(self, item):
        self.cart.append(item)


jawad = Shop("Jawad")
jawad.addToCart("T Shart")
jawad.addToCart("Shorts")

print(jawad.cart)

jisan = Shop("Jisan")
jisan.addToCart("Mobile")

print(jisan.cart)


# istance attribute
class Shopping:
    def __init__(self, buyer):
        self.buyer = buyer
        self.cart = [] #cart is an instance attribute
    def addToCart(self,item):
        self.cart.append(item)

misha = Shopping("Misha")
misha.addToCart("I Phone")
print(misha.cart)

alif = Shopping("Alif")
alif.addToCart("garments")
print(alif.cart)

        