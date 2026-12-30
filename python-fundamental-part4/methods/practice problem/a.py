#product store
#1 -> Design & create an online store for Products(name,price)

#2 -> Track total products being created

#3 -> Create a static method to calculate discount pn each product on a % parameter


#1 ->Ans:
class Product:
    def __init__(self,name,price):
        self.name = name
        self.price = price

    def get_info(self):
        print(f"price of {self.name} is {self.price}")

p1 = Product("phone",10_000)
p2 = Product("laptop",50_000)
p3 = Product("pen",10)

p1.get_info()