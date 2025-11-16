class Products:
    def __init__(self, title, price, quantity):
        self.title = title
        self.price = price
        self.quantity = quantity

    def info(self):
        return f" title:{self.title} , price:{self.price} , quantity:{self.quantity}"




p1 = Products("olma", 1000, 100)
p2 = Products("banan", 2000, 60)
p3 = Products("nok", 3000, 120)
p4 = Products("tuxum", 1000, 1120)
p5 = Products("anor", 3000, 120)
product_baza = [p1, p2, p3,p4,p5]
