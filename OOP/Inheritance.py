# base class, parent class, common attribute + functionality class
# derived class, child class, uncommon attribute + functionality class

""" 
Base class
Derived class

Example:
1. simple inheritance: parent class --> child class (Gadget ---> Phone) (Gadget ---> Laptop)
2. Multi-level inheritance: Grand --> Parent --> Child (Vehicle --> Bus --> ACBus)
3. Muliple inheritance: Student (Family, School, Sprots)
4. Hybrid: Grandpa --> Father, Uncle, Aunty --> Child (Father, Uncle)

 """

class Gadget:
    def __init__(self,brand,price,color,origin) -> None:
        self.brand = brand
        self.price = price
        self.color = color
        self.origin = origin
    
    def run(self):
        return f'Running Device: {self.brand}'

class Laptop:
    def __init__(self,memory,ssd)->None:
        self.memory = memory
        self.ssd = ssd
    
    
    def coding(self):
        return f'Learning python and practicing'

class Phone(Gadget):
    def __init__(self,dualSim,brand,price,color,origin) -> None:
        self.dualSim = dualSim
        super().__init__(brand,price,color,origin)
    
    def __repr__(self):
        return f"Phone: {self.dualSim}"
    
    
    def phoneCall(self,number,text):
        return f"Sending SMS to: {number} with {text}"
    
 
# inheritance
myPhone = Phone(True,"apple",100000,"red","USA")
print(myPhone.brand)
print(myPhone)