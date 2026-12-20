# global variable
balance = 5000

def buyThings(item,price):
    # local variable
    # we cannot set global variable value from andy fnc
    global balance 
    print(f"balance inside the fnc: ",balance)
    print(f"balance before buying {item}: ",balance)
    balance=balance - price
    print(f"balance after buying {item}: ",balance)
buyThings("sunglass",1000)

