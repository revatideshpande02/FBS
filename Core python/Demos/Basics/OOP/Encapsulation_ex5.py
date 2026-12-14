class Car:
    def __init__(self,name,brand,color):
        self.name = name
        self.brand = brand
        self.color = color

    def getName(self):
        return self.name
    def setName(self,newName):
        self.name = newName

    def getBrand(self):
        return self.brand
    def setBrand(self,newBrand):
        self.brand = newBrand

    def getColor(self):
        return self.color
    def setColor(self,newColor):
        self.color = newColor

    def display(self):
        print(f'TELL ME YOUR FAVORITE CAR')
        print(f'car name:{self.name} brand:{self.brand} colour:{self.color}')

c1=Car("M4","BMW","Black(carbon fibre)")

c1.display()

    