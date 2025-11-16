from user_model import User, user_baza
from products_model import Products, product_baza


class Shop:
    def __init__(self, tile):
        self.title = tile
        self.baza = []
        self.users = []
        self.balance = 0

    def add_product(self):
        title = input("title:")
        price = input("price:")
        quantity = input("quantity:")
        p = Products(title, price, quantity)
        self.baza.append(p)


    def view_products(self):
        count = 0
        for item in self.baza:
            count += 1
            print(f"{count}.", item.info())

    def login(self):
        username = input("username: ")
        password = input("password: ")
        user = User(username, None, None, False, password)
        for item in self.users:
            if item.name == username and item.password == password:
                return item
        return user

    def view_balanss(self):
        print(f"=====shop balance:{self.balance}=====")




def delete_prod(s: Shop):
    s.view_products()
    index = int(input("ochiriladigan mahsulot indeksi-->"))
    product_baza.pop(index - 1)
    print(f"====={index}-WAS DELETED=====")


shop = Shop("Shop")
shop.users = user_baza
shop.baza = product_baza




def delete_pro_user(u: User):
    print(u.view_products())
    index = int(input("ochiriladigan mahsulot indeksi-->"))
    u.basket.pop(index - 1)
    print(f"====={index}-WAS DELETED=====")


def admin_manager(u:User,s: Shop):
    while True:
        kod2 = input(
            " 1.add product \n 2.delete products \n 3.view products \n 4.change info \n 5.view balance \n 6.exit-->")
        if kod2 == "1":
            s.add_product()
        elif kod2 == "2":
            delete_prod(s)
        elif kod2 == "3":
            print("=====PRODUCTS=====")
            s.view_products()
            print("=====END=====")
        elif kod2 == "4":
             pass
        elif kod2 == "5":
            s.view_balanss()
        else:
            break


def user_manage(u: User, s: Shop):
    while True:
        kod = input(
            " 1.view products and select \n 2.view basket \n 3.delete product from basket \n 4.view balance \n 5.exit: ")
        if kod == "1":
            s.view_products()
            index = input("index:")
            quantity = int(input("qancha-->"))
            p1 = s.baza[int(index) - 1]
            p2 = Products(p1.title, (p1.price * quantity), quantity)
            u.basket.append(p2)
        elif kod == "2":
            u.view_products()
        elif kod == "3":
            delete_pro_user(u)
        elif kod == "4":
            u.view_money()
        else:
            break


def shop_manager(s: Shop):
    while True:
        kop1 = input(" 1.log in \n 2.exit: ")
        if kop1 == "1":
            user = s.login()
            if user.type == "admin":
                admin_manager(user, s)
            elif user.type == "user":
                user_manage(user, s)
            else:
                print("xato")
        else:
            break
