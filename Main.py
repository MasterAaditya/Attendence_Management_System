
class Employee:

    
    def __init__(self, name, department, working_days, days_present):

        self.name = name
        self.department = department
        self.working_days = working_days
        self.days_present = days_present

    def calculate_percentage(self):

        percentage = (self.days_present / self.working_days) * 100

        return percentage

    def display_details(self):

        print("Name               :", self.name)
        print("Department         :", self.department)
        print("Working Days       :", self.working_days)
        print("Days Present       :", self.days_present)
        print("Attendance (%)     :", self.calculate_percentage())



emp1 = Employee("Priya Verma", "Marketing", 25, 20)

emp2 = Employee("Amit Patel", "IT", 25, 22)

emp3 = Employee("Rahul Sharma", "HR", 25, 18)



emp1.display_details()

print("------------------------------")

emp2.display_details()

print("------------------------------")

emp3.display_details()



total_present = emp1.days_present + emp2.days_present + emp3.days_present

print("Total Present Days:", total_present)