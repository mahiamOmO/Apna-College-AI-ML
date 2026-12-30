class Laptop:
    storage_type = "ssd"
    def __init__(self,RAM,storage):
        self.RAM = RAM
        self.storage = storage

    @classmethod
    def get_storage_type(cls):
        print(f"storage_type= {cls.storage_type}")

    def get_info(self):    #instance method
        print("for laptop has {self.RAM} RAM & {self.storage} {storage_type}")
  

l1 = Laptop("8gb","512gb")
l2 = Laptop("16gb","256gb")

l1.get_storage_type()   #by object it can be called