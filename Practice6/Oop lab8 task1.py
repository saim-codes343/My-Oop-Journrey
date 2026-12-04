class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")
       
    def __str__(self):
        return f"Person(Name = {self.name}, Age = {self.age})"
    
class Student(Person):
    def __init__(self, name, age, rollno, grade):
        super().__init__(name, age)
        self.rollno = rollno
        self.grade = grade

    def __str__(self):
       super_str = super().__str__()
       return f"{super_str}, Student(Rollno = {self.rollno}, Grade = {self.grade})"   
print("Creating a Person object:")
x=input("Enter name of person: ")
y=int(input("Enter age of person: "))
p = Person(x, y)    
p.introduce()
z=int(input("Enter rollno of student: "))
w=input("Enter grade of student: ")
s = Student(x, y, z, w)
print(s)