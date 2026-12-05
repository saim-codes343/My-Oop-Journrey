class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def start(self):
        print("Vehicle is starting.")
    
    def __str__(self):
        return f"Vehicle(Brand = {self.brand}, Speed = {self.speed})"
    
    def __del__(self):
        print("Vehicle is being destroyed.")
        
class Car(Vehicle):
    def __init__(self, brand, doors, speed):
        super().__init__(brand, speed)
        self.doors = doors
   
   
   
    def honk(self):
        print(f"The {self.brand} car is honking.")
    def __str__(self):
        super_str = super().__str__()
        return f"{super_str}, Car(Doors = {self.doors})"
    def __del__(self):
        print("Car is being destroyed.")
        super().__del__()
        
class eCar(Car):
    def __init__(self, brand, doors, speed, battery_capacity):
        super().__init__(brand, doors, speed)
        self.battery_capacity = battery_capacity

    def charge(self):
        print(f"The {self.brand} electric car is charging with a battery capacity of {self.battery_capacity} kWh.")
    
    def start(self):
        print(f"The {self.brand} electric car is starting silently at a speed of {self.speed} km/h.")
        
    def __str__(self):
        super_str = super().__str__()
        return f"{super_str}, eCar(Battery Capacity = {self.battery_capacity})"
    def __del__(self):
        print("eCar is being destroyed.")
        super().__del__()
            
a = Car("Toyota", 4, 120)
c = eCar("Tesla", 4, 150, 100)

print(a)
print(c)

a.start()
c.start()
print("\nmethod resolution order")
print(eCar.__mro__)
print("\nDeleting objects")
del a   
print("Car object deleted.")
del c

