class StudentSchoolInfo:
    def __init__(self, school, city):
        self.school = school
        self.city = city

    def __str__(self):
        return f"School: {self.school} {self.city}"


class StudentInfo(StudentSchoolInfo):
    def __init__(self, school, city, name, roll_no, program, semester_fee):
        super().__init__(school, city)
        self.name = name                      # student's name (new)
        self.roll_no = roll_no
        self.program = program
        self.semester_fee = semester_fee

    def annual_fee(self):
        return 2 * self.semester_fee

    def __str__(self):
        return (super().__str__()
                + f"\nStudent: {self.name}"
                + f"\nRoll No: {self.roll_no}"
                + f"\nProgram: {self.program}"
                + f"\nSemester Fee: {self.semester_fee}"
                + f"\nAnnual Fee: {self.annual_fee()}")   # required call


s1 = StudentInfo("Beaconhouse", "Lahore", "Ali Khan", 101,
                 "BS Computer Science", 150000)
s2 = StudentInfo("City School", "Karachi", "Sara Ahmed", 102,
                 "BS Software Engineering", 140000)
print(s1)
print(s2)