class Vehicle:
    def __init__(self,name,color,price):
        self.name=name
        self.color=color
        self.price=price
    def show(self):
        print("Details:",self.name,self.color,self.price)
    def max_speed(self):
        print("Vehicle max speed is 120")
    def change_gear(self):
        print("vehicle change 6 gear")
    
class Car(Vehicle):
    def max_speed(self):
        super().max_speed()
        print("Car max speed is 240")
    def change_gear(self):
        super().change_gear()
        print("Car change to the 7 gear")
car=Car("Car 2000xpa","Blue",20032)
car.show()
car.max_speed()
car.change_gear()

vehicle=Vehicle("Truck x1","White",75000)
vehicle.show()
vehicle.max_speed()