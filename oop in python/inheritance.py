# when one class(child/drived)drives the properties & methods of another class(parent/base)

class car:
    @staticmethod
    def start():
        print("car started..")
    
    @staticmethod
    def stop():
        print("car stopped.")
    
class ToyotaCar(car):
    def __init__(self,name):
        self.name = name

car1 = ToyotaCar("fortuner")
car2 = ToyotaCar("hycross")

print(car1.name)
print(car1.start)

# types of inheritance 

# single- one base to derive.
# multilevel - one base to two or more derive.
# multiple - multiple base to one derive.