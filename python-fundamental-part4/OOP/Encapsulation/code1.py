class BankAccount:
    def __init__(self, name, balance):
        self.name = name          # public attribute
        self._balance = balance   # protected attribute
        self.__balance = balance  # private attribute

    def get_balance(self):        #getter
        return self.__balance     # private attribute accessed inside the class
    

acc1 = BankAccount("Rahul", 100_000)

# Public attribute can be accessed from anywhere
#print(acc1.name)

# Private attribute accessed through getter method
print(acc1.get_balance())
