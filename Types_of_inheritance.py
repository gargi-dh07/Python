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


#MULTIPLE INHERITANCE = when a child class inherits from more than one parent class.

class Teacher:
    def __init__(self, salary):
        self.salary= salary

class Student:
    def __init__(self, gpa):
        self.gpa = gpa

class TA(Teacher, Student):
    def __init__(self, salary, gpa, name):
        super().__init__(salary)
        Student.__init__(self, gpa)
        self.name= name

ta1= TA(75_000, 9.8, "aaditya")

print(ta1.name, ta1.gpa, ta1.salary)
