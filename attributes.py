class student:
    college_name= "Aadityanandan University"
    location= "bhatinda"

    def __init__(self, name,cgpa):
        self.name= name
        self.cgpa= cgpa

stud_1= student("aaditya", 9)

print(stud_1.name)
print(stud_1.college_name)
print(stud_1.location)


