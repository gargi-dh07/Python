class student:
    def __init__(self):
        print("this is a constructor")

student_1= student()

#taking different variables

class Student:
    def __init__(self, name, cgpa):
        self.name = name
        self.cgpa = cgpa

student_1= Student("kiran",",",9)
student_2= Student("varda",",",8.5)

print(student_1.name, student_1.cgpa)
print(student_2.name, student_2.cgpa)


