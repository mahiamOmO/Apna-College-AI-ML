class BankAccount:
    def __init__(self,name,balance):
        self.name = name   #public attribute
        self._balance = balance #protected attribute
       
        

acc1 = BankAccount("Rahul",100_000)
print(acc1.name,acc1._balance)
