class BankAccount:
    def __init__(self, name, balance, id):
        self.name = name         #public attribute
        self._balance= balance   #protected attribute
        self.__id = id           #private attribute


acc1= BankAccount( "Aaditya", 1_00_000, "aadie_16")
acc2= BankAccount("Gargi", 10_000, "gargie_03")

print(acc1.name, acc1._balance, acc1.__id)

