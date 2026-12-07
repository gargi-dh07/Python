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


