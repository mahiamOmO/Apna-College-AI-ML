
class Product:
    count = 0

    def __init__(self, name, price):
        self.name = name
        self.price = price
        Product.count += 1

    def get_info(self):  # instance method
        print(f"price of {self.name} is {self.price}")

    @classmethod
    def get_count(cls):
        print(f"total products created = {cls.count}")

    @staticmethod
    def cal_discount(price, discount):
        print(f"discounted price = {price - (discount * price / 100)}")


p1 = Product("phone", 10_000)
p2 = Product("laptop", 50_000)
p3 = Product("pen", 10)


Product.get_count()

p1.cal_discount(p1.price, 12)   #static method can be called by object also but it is not recommended. It should be called by class name only.
 