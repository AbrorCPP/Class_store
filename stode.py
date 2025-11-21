class Product:
    def __init__(self,name,year,price,title):
        self.name = name
        self.year = year
        self.price = price
        self.title = title

class Phone(Product):
    def __init__(self,name,year,price,title,memory,storage,screen):
        super().__init__(name,year,price,title)
        self.memory = memory
        self.storage = storage
        self.screen = screen

class TV(Product):
    def __init__(self,name,year,price,title,lenght,warranty,screen):
        super().__init__(name,year,price,title)
        self.lenght = lenght
        self.warranty = warranty
        self.screen = screen

class PC(Product):
    def __init__(self, name, year, price,title, memory, cpu, gpu):
        super().__init__(name, year, price,title)
        self.memory = memory
        self.cpu = cpu
        self.gpu = gpu

class Main:
    def __init__(self,name):
        self.name = name
        self.baza = []

    def add_Pro(self):
        b = input("What would you like to add?\n1-Phone\n2-TV\n3-PC\n--->")
        name = input("Enter the name: ")
        year = input("Enter the year: ")
        price = input("Enter the price: ")
        if b == "1":
            memory = input("Enter the memory: ")
            storage = input("Enter the storage: ")
            screen = input("Enter the screen: ")
            title = "Phone"
            s1 = Phone(name,year,price,title,memory,storage,screen)
            self.baza.append(s1)
            print("Added succesfully")
        elif b == "2":
            lenght = input("Enter the lenght: ")
            warranty = input("Enter the warranty year: ")
            screen = input("Enter the screen: ")
            title = "TV"
            s2 = TV(name,year,price,title,lenght,warranty,screen)
            self.baza.append(s2)
            print("Added succesfully")
        elif b == "3":
            memory = input("Enter the memory: ")
            cpu = input("Enter the cpu: ")
            gpu = input("Enter the gpu: ")
            title = "PC"
            s3 = PC(name,year,price,title,memory,cpu,gpu)
            self.baza.append(s3)
            print("Added succesfully")
        else:
            pass

    def Print_pro(self):
        b = input(" 1.Print all\n 2.Print by product\n --->: ")
        if b == "1":
            for i in self.baza:
                if i.title == "Phone":
                    print(f"Title: {i.title}, Price: {i.price}, Name: {i.name}, Year: {i.year}, memory: {i.memory}, Storage: {i.storage}, Screen: {i.screen}")
                if i.title == "TV":
                    print(f"Title: {i.title}, Price: {i.price}, Name: {i.name}, Year: {i.year}, Lenght: {i.length}, Warranty: {i.warranty}, Screen: {i.screen}")
                if i.title == "PC":
                    print(f"Title: {i.title}, Price: {i.price}, Name: {i.name}, Year: {i.year}, memory: {i.memory}, Cpu: {i.cpu}, GPU: {i.gpu}")
        elif b == "2":
            b1 = input("Enter the title: ")
            for i in self.baza:
                if i.title == "Phone" and i.title == b1:
                    print(f"Title: {i.title}, Price: {i.price}, Name: {i.name}, Year: {i.year}, memory: {i.memory}, Storage: {i.storage}, Screen: {i.screen}")
                if i.title == "TV" and i.title == b1:
                    print(f"Title: {i.title}, Price: {i.price}, Name: {i.name}, Year: {i.year}, Lenght: {i.length}, Warranty: {i.warranty}, Screen: {i.screen}")
                if i.title == "PC" and i.title == b1:
                    print(f"Title: {i.title}, Price: {i.price}, Name: {i.name}, Year: {i.year}, memory: {i.memory}, Cpu: {i.cpu}, GPU: {i.gpu}")
    def edit_pro(self):
        k = input("Enter the product name: ")
        for i in self.baza:
            if i.name == k and i.title == "Phone":
                i.name = input("Enter the name: ")
                i.year = input("Enter the year: ")
                i.price = input("Enter the price: ")
                i.memory = input("Enter the memory: ")
                i.storage = input("Enter the storage: ")
                i.screen = input("Enter the screen: ")
                print("Updated successfully")
            elif i.name == k and i.title == "TV":
                i.name = input("Enter the name: ")
                i.year = input("Enter the year: ")
                i.price = input("Enter the price: ")
                i.lenght = input("Enter the lenght: ")
                i.warranty = input("Enter the warranty year: ")
                i.screen = input("Enter the screen: ")
                print("Updated successfully")
            elif i.name == k and i.title == "PC":
                i.name = input("Enter the name: ")
                i.year = input("Enter the year: ")
                i.price = input("Enter the price: ")
                i.memory = input("Enter the memory: ")
                i.cpu = input("Enter the cpu: ")
                i.gpu = input("Enter the gpu: ")
                print("Updated successfully")

    def delete_pro(self):
        k = input("Enter the product name: ")
        for i in self.baza:
            if i.name == k:
                self.baza.remove(i)
                print("Removed successfully")


mah = Main("Yandex")

def SHOP():
    while True:
        a = input(" 1.Add product\n 2.Print Products\n 3.Update products\n 4.Delete products\n 5.Exit --->")
        if a == "1":
            mah.add_Pro()
        elif a == "2":
            mah.Print_pro()
        elif a == "3":
            mah.edit_pro()
        elif a == "4":
            mah.delete_pro()
        else:
            break

SHOP()




