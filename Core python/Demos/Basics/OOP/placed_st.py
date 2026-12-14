class student:
    scount = 0
    def __init__(self,frnno,name,batch):
        self.frnno=frnno
        self.name=name
        self.batch=batch
        student.scount+=1
    
    def getFrnno(self):
        return self.frnno
    def setFrnno(self,newFrnno):
        self.frnno=newFrnno
    
    def getName(self):
        return self.name
    def setName(self,newName):
        self.name=newName
    
    def getBatch(self):
        return self.batch
    def setBatch(self,newBatch):
        self.batch=newBatch

    def display(self):
        print(f'frn ={self.frnno} | name ={self.name} | batch ={self.batch}')

class placed_student(student):
    def __init__(self,frnno,name,batch ,company):
        super().__init__(frnno,name,batch)
        self.company = company

    def getCompany(self):
        return self.company
    def setCompany(self,newCompany):
        self.company=newCompany
    
    
    
    def display(self):
        super().display()
        print(f'company ={self.company}')
    



s1 = student(12,"reva","Aug2026")
s2 = placed_student(13,"swarda","sept2026" , "Google")

s1.display()
s2.display()
print('Student count =',student.scount)
