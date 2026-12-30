class Laptop:
    storage_type = "ssd"
    def __init__(self,RAM,storage):
        self.RAM = RAM
        self.storage = storage

    @classmethod
    def get_storage_type(cls):
        print(f"storage_type= {cls.storage_type}")

    @staticmethod
    def cal_discount(price,discount):
        final_price = price - (discount * price/100)
        print(f"discounted price = {final_price}")

    def get_info(self):    #instance method
        print("for laptop has {self.RAM} RAM & {self.storage} {storage_type}")
  

l1 = Laptop("8gb","512gb")
l2 = Laptop("16gb","256gb")

fnx => (price, discount) => final price (100,10)

