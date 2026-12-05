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

class laptop:
    storage_type= "ssd"

    def __init__(self, RAM, storage):
        self.RAM= RAM
        self.storage= storage

    def get_info(self):
        print(f"laptop has {self.RAM} RAM, and {self.storage} storage with {self.storage_type} Storage type")

l1= laptop ("16GB", "1TB")
l1.get_info()

#USING CLASS METHOD

class laptop:
    storage_type = "ssd"

    def __init__(self, RAM, storage):
        self.RAM = RAM
        self.storage = storage

    @classmethod
    def get_storage_type(cls):
        print(f"laptop has {cls.storage_type} Storage type")

    @staticmethod
    def calc_discount(price, discount):
        print(f"Price after discount is {price - (price * discount / 100)}")


l1 = laptop("16GB", "1TB")
l1.get_storage_type()
l1.calc_discount(40_000, 10)
