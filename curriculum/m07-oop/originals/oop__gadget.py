class Laptop:
    def __init__(self,brand,price,color,memory)->None:
        self.brand = brand
        self.price = price
        self.color = color
        self.memory = memory
    
    def run(self):
        return f'Running laptop: {self.brand}'
    def coding(self):
        return f'Learning python and practicing'

class Phone:
    def __init__(self,brand,price,color,dualSim) -> None:
        self.brand = brand
        self.price = price
        self.color = color
        self.dualSim = dualSim
    
    def run(self):
        return f'Running phone: {self.brand}'
    
    def phoneCall(self,number,text):
        return f"Sending SMS to: {number} with {text}"
    
