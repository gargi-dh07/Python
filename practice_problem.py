class Product:
    count=0

    def __init__(self, name, price):
        self.name= name
        self.price= price
        Product.count += 1  

    def get_info(self):
        print(f"price of {self.name} is {self.price}")

    @classmethod
    def get_count(cls):
        print(f"Total products created: {cls.count}")

    @staticmethod
    def calc_diccount (price, discount):
        print(f"discounted price= {price * discount/100}")

p1= Product("phone", 10_000)
p2= Product("laptop", 40_000)

p1.get_info()
p1.get_count()
p1.calc_diccount(10_000, 12)