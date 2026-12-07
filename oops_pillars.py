#ENCAPSULATION= Wrapping data and fucnction into a single unit.


class BankAccount:
    def __init__(self, name, balance, id):
        self.name = name         #public attribute
        self._balance= balance   #protected attribute
        self.__id = id           #private attribute

    def get_balance(self): #getter for balance
        return self._balance
    
    def set_balance(self, NewBalance): #setter for balance
        self._balance = NewBalance

    def get_id(self): #getter for id
        return self.__id
    

acc1= BankAccount( "Aaditya", 1_00_000, "aadie_16")
acc2= BankAccount("Gargi", 10_000, "gargie_03")

print(acc1.name, acc1._balance, acc1.get_id())
print(acc1.get_id())
print(acc1.get_balance())


print(acc1._BankAccount__id) #accessing private attribute using name mangling   

#INHERITANCE = reusing attributes and metthods from a parent (base) class.


class Employee:                     #parent class           
    start_time= "9:00 AM"
    end_time= "5:00 PM"

    def change_time(self, new_end_time):
        self.end_time = new_end_time
        
class Teacher(Employee):              #child class 1
    def __init__(self, subject):
        self.subject= subject

teacher1= Teacher("Maths")
teacher1.change_time("6:00 PM")
print(teacher1.subject, teacher1.start_time, teacher1.end_time)

class AdminStaff(Employee):              #child class 2 
    def __init__(self, role):
        self.role= role

AD1= AdminStaff("principal")
AD1.change_time("7:00 PM")
print(AD1.role, AD1.start_time, AD1.end_time)
