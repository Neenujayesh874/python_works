class Car:

    name:str

    brand:str

    price:int

    color:str

    def set_car(self,name,brand,price,color):

        self.name=name

        self.brand=brand

        self.price=price

        self.color=color

    def display(self):

        print("car name:",self.name)

        print("car brand:",self.brand)

        print("car price:",self.price)

        print("car color:",self.color)


car_instance1=Car()

car_instance2=Car()

car_instance1.set_car("Swift","Maruti Suzuki",800000,"Black")

car_instance2.set_car("Altis","Toyota",1500000,"Silver")

car_instance1.display()

car_instance2.display()