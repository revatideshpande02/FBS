class Employee:
    def __init__(self,id,name,sal):
        self.id = id
        self.name = name
        self.sal = sal
        
    def getId(self):
        return self.id
    def setId(self,newId):
        self.id=newId

    def getName(self):
        return self.name
    def setName(self,newName):
        self.name=newName

    def getSal(self):
        return self.sal
    def setSal(self,newSal):
        self.sal=newSal

    def display(self):
        print(f'ID={self.id} Name={self.name} salary={self.sal}')
        # print(self.id)
        # print(self.name)
        # print(self.sal)

e1 = Employee(1,"Revati",1234567252)
e2 = Employee(2,"Ishwari",45144625)

e1.display()
e2.display()
print(e1.getName())
print(e1.setName("Smriti"))
print(e1.getName())