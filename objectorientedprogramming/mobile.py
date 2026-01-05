class Mobile:

    def __init__(self,title,price,brand,features):

        self.title=title

        self.price=price

        self.brand=brand

        self.features=features

    def display(self):

        print(f"title:{self.title} price:{self.price} brand:{self.brand} features:{self.features}")

mobile_instance1=Mobile("iphone 13",35000,"iphone","camera quality")

mobile_instance2=Mobile("iphone 16 plus",94000,"iphone","data security")

mobile_instance1.display()

mobile_instance2.display()