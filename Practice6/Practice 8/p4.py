class Employee:
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    def __str__(self):
        return 'Name: ' + self.name + '\nEmployee ID: ' + str(self.emp_id) + \
               '\nSalary: ' + str(self.salary)


class Manager(Employee):
    def __init__(self, name, emp_id, salary, department, team_size):
        super().__init__(name, emp_id, salary)
        self.department = department
        self.team_size = team_size

    def annual_salary(self):
        return self.salary * 12

    def __str__(self):
        return super().__str__() + '\nDepartment: ' + self.department + \
               '\nTeam Size: ' + str(self.team_size) + \
               '\nAnnual Salary: ' + str(self.annual_salary())


m1 = Manager('Ahmed', 501, 100000, 'Development', 8)
m2 = Manager('Fatima', 502, 120000, 'Quality Assurance', 5)

print(m1)
print()
print(m2)