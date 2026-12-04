class Employee:
    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary

    def  calculate_salary(self):
        return self.base_salary
    
    def __str__(self):
        return f"Employee(Name = {self.name}, Base Salary = {self.base_salary})"
class Manager(Employee):
    def __init__(self, name, base_salary, bonus):
        super().__init__(name, base_salary)
        self.bonus = bonus

    def calculate_salary(self):
       return super().calculate_salary() + self.bonus
    def __str__(self):
        super_str = super().__str__()
        return f"{super_str}, Manager(Bonus = {self.bonus})"


class Developer(Employee):
    def __init__(self, name, base_salary, overtime_hours, overtime_rate):
        super().__init__(name, base_salary)
        self.overtime_hours = overtime_hours
        self.overtime_rate = overtime_rate

    def calculate_salary(self):
        return super().calculate_salary() + (self.overtime_hours * 500)
    def __str__(self):
        super_str = super().__str__()
        return f"{super_str}, Developer(Overtime Hours = {self.overtime_hours}, Overtime Rate = {self.overtime_rate})"
a = Manager("Alice", 50000, 10000)
b = Developer("Bob", 40000, 10, 50)
print(a)
print(b)
    
    
        