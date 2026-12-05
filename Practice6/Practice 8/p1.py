class Person:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return 'Name: ' + self.name


class Student(Person):
    def __init__(self, name, roll_no):
        super().__init__(name)
        self.roll_no = roll_no

    def __str__(self):
        return super().__str__() + '\n' + 'Roll No: ' + str(self.roll_no)

s1 = Student('Ali', 101)
print(s1)
s2 = Student('Saim', 'F25BBITMB044')
print(s2)