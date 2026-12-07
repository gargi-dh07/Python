#multi level inheritance

class Employee:
    start_time= "9:00 AM"
    end_time= "5:00 PM"

class AdminStaff(Employee):              
    def __init__(self, role):
        self.role= role 

class Accountant(AdminStaff):
    def __init__(self, role, salary):
        super().__init__(role)
        self.salary= salary

acc1= Accountant("CA", 10_000)

print(acc1.role, acc1.salary, acc1.start_time, acc1.end_time)
