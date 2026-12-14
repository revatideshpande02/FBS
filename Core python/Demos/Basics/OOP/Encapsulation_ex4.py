class Laptop:
    def __init__(self,id,brand):
        self.id = id
        self.brand = brand

    def getID(self):
        return self.id
    def setId(self,newId):
        self.id = newId

    def getBrand(self):
        return self.brand
    def setBrand(self,newBrand):
        self.brand = newBrand


    def display(self):
        print(f'            $$$Laptop$$$     ')
        print(f'Laptop id:{self.id}     Laptop brand:{self.brand}')

l1 = Laptop(1234 , "Apple")

l1.display()