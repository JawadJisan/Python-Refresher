class Shop:
    cart = []                      # class attribute: ONE list for all shops

    def __init__(self, buyer):
        self.buyer = buyer

    def add_to_cart(self, item):
        self.cart.append(item)     # mutates the shared list


jawad, jisan = Shop("Jawad"), Shop("Jisan")
jawad.add_to_cart("T-shirt")
jisan.add_to_cart("Mobile")
print(jawad.cart, jawad.cart is jisan.cart)     # both see everything!


class Shopping:
    tax_rate = 0.05                # fine: an immutable shared default

    def __init__(self, buyer):
        self.buyer = buyer
        self.cart = []             # instance attribute: one per object


misha, alif = Shopping("Misha"), Shopping("Alif")
misha.cart.append("iPhone")
print(misha.cart, alif.cart)

alif.tax_rate = 0.10               # creates an INSTANCE attribute on alif only
print(misha.tax_rate, alif.tax_rate, Shopping.tax_rate)
