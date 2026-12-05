class Car_Make_Info:
    def __init__(self, company_name, country):
        self.company_name = company_name
        self.country = country

    def __str__(self):
        return f"Make: {self.company_name} {self.country}"


class CarInfo(Car_Make_Info):                       # fix 1: inherit
    def __init__(self, company_name, country, car_name, cc, no_of_seats):
        super().__init__(company_name, country)     # fix 2: pass parent's data up
        self.car_name = car_name
        self.cc = cc
        self.no_of_seats = no_of_seats

    def __str__(self):                              # fix 3: reuse parent's __str__
        return (super().__str__()
                + f"\nCar: {self.car_name} {self.cc}"
                + f"\nSeating Capacity: {self.no_of_seats}")


c1 = CarInfo("Toyota", "Japan", "Toyota Altis", 1500, 5)
c2 = CarInfo("Toyota", "Pakistan", "Toyota Corolla", 1300, 5)
print(c1)
print(c2)