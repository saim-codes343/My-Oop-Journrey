class HospitalInfo:
    def __init__(self, hospital, city):
        self.hospital = hospital
        self.city = city

    def __str__(self):
        return f"Hospital: {self.hospital} {self.city}"


class DoctorInfo(HospitalInfo):
    def __init__(self, hospital, city, name, specialty, fee, patients_per_day):
        super().__init__(hospital, city)
        self.name = name
        self.specialty = specialty
        self.fee = fee
        self.patients_per_day = patients_per_day

    def daily_income(self):
        return self.fee * self.patients_per_day

    def monthly_income(self):
        return self.daily_income() * 30

    def __str__(self):
        return (super().__str__()
                + f"\nDoctor: {self.name}"
                + f"\nSpecialty: {self.specialty}"
                + f"\nConsultation Fee: {self.fee}"
                + f"\nPatients per Day: {self.patients_per_day}"
                + f"\nDaily Income: {self.daily_income()}"
                + f"\nMonthly Income: {self.monthly_income()}")


class NurseInfo(HospitalInfo):
    def __init__(self, hospital, city, name, shift, hourly_rate, hours_per_week):
        super().__init__(hospital, city)
        self.name = name
        self.shift = shift
        self.hourly_rate = hourly_rate
        self.hours_per_week = hours_per_week

    def weekly_salary(self):
        return self.hourly_rate * self.hours_per_week

    def __str__(self):
        return (super().__str__()
                + f"\nNurse: {self.name}"
                + f"\nShift: {self.shift}"
                + f"\nHourly Rate: {self.hourly_rate}"
                + f"\nHours per Week: {self.hours_per_week}"
                + f"\nWeekly Salary: {self.weekly_salary()}")


print("\n===== Task 4 =====")
print(DoctorInfo("Shifa", "Islamabad", "Dr. Ahmed", "Cardiology", 3000, 12))
print(NurseInfo("Shifa", "Islamabad", "Fatima", "Night", 800, 40))
