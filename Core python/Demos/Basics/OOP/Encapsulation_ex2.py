class Dog:
    def __init__(self,name,age,breed,size):
        self.name = name
        self.age = age
        self.breed = breed
        self.size = size

    def getName(self):
        return self.name
    def setName(self,newName):
        self.name = newName

    def getAge(self):
        return self.age
    def setAge(self,newAge):
        self.age = newAge

    def getBreed(self):
        return self.breed
    def setBreed(self,newBreed):
        self.breed = newBreed

    def getSize(self):
        return self.size
    def setSize(self,newSize):
        self.size = newSize


    def display(self):
        print(f'name:{self.name} age: {self.age} breed: {self.breed} size: {self.size}')

D1=Dog("Joey",6,"labradoor","large")
D2=Dog("Leo",2,"beagle","small")
D3=Dog("Tuffy","11Month","Indie","Medium")

D1.display()
D2.display()
D3.display()

print(D1.setName("Bingo"))
print(D1.getName())