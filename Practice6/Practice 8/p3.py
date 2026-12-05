class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return 'Name: ' + self.name + '\nAge: ' + str(self.age)


class Student(Person):
    def __init__(self, name, age, roll_no, program):
        super().__init__(name, age)
        self.roll_no = roll_no
        self.program = program

    def __str__(self):
        return super().__str__() + '\nRoll No: ' + str(self.roll_no)+ '\nProgram: ' + self.program


s1 = Student('Ali', 20, 101, 'BS Computer Science')
s2 = Student('Saim', 19, 'F25BBITMB044', 'BBIT')

print(s1)
print()
print(s2)