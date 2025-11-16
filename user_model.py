class User:
    def __init__(self, name, phone, balance, types, password):
        self.view_basket = None
        self.name = name
        self.password = password
        self.phone = phone
        self.basket = []
        self.balance = balance
        self.type = types

    def info(self):
        return f"name:{self.name},phone:{self.phone},balance:{self.balance}"

    def view_products(self):
        counts = 0
        print("===BASKET===")
        for item in self.basket:
            counts += 1
            print(f"{counts}.{item.info()}")
        print("===END===")

    def view_money(self):
        print(f"balance:{self.balance}")


admin = User("admin", 971113421, "30000000", "admin", "123")
user1 = User("umid", 12343567, "1000000", "user", "123")
user2 = User("user2", 13435143, "304000", "user", "123")

user_baza = [admin, user2, user1]
