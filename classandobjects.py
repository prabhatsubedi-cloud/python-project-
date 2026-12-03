class Laptop:
    def __init__(self,name,brand,ram):
        self.name = name
        self.brand = brand
        self.ram = ram

    def display(self):
        print("Laptop Name:", self.name)
        print("Brand:", self.brand)
        print("Ram:", self.ram)


l1 = Laptop("Nitro v15","Acer","8GB")
l2 = Laptop("Vivobook","Asus","16GB")
l3 = Laptop("Pavilion","Dell","32GB")

l1.display()
l2.display()
l3.display()



        

    