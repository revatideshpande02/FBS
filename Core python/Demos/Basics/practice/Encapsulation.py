class Patient:
    def __init__(self,id,name):
        self.id = id
        self.name = name

    def getid(self):
        return self.id
    def setid(self,newid):
        self.id = newid

    def getname(self):
        return self.name
    def setname(self,newname):
        self.name = newname

    def display(self):
        print(f'id ={self.id} name ={self.name}')

p1 = Patient(1,'Reva')
p2 = Patient(2,'vishu')
p1.display()
p2.display()