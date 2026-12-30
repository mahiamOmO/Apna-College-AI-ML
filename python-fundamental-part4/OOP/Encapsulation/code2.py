class BankAccount:
    def __init__(self, name, balance):
        self.name = name          # public attribute
        self._balance = balance   # protected attribute
        self.__balance = balance  # private attribute

    def get_balance(self):        #getter
        return self.__balance     # private attribute accessed inside the class

    def set_balance(self, newbalance):  #setter
        self.__balance = newbalance



acc1 = BankAccount("Rahul", 100_000)
acc1.set_balance(200_000)
print(acc1.name,acc1.get_balance())  # private attribute accessed outside the class
print(acc1.name,acc1._BankAccount__balance)