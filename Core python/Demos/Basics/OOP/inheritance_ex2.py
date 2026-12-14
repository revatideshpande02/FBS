class Person:
    def __init__(self,pno,pname,pcity):
        self.pno=pno
        self.pname=pname
        self.pcity=pcity

    def getPno(self):
        return self.pno
    def setPno(self,newPno):
        self.pno = newPno

    def getPname(self):
        return self.pname
    def setPname(self,newPname):
        self.pname = newPname 

    def getPcity(self):
        return self.pcity
    def setPcity(self,newPcity):
        self.pcity = newPcity  

    def display(self):
        print(f'name={self.pname} | phn no={self.pno} | city={self.pcity}')
        

class Dog(Person):
    dcount=0
    def __init__(self,pno,pname,pcity,dname):
        super().__init__(pno,pname,pcity)

        self.dname = dname
        Dog.dcount+=1

    def getDname(self):
        return self.dname
    def setDname(self,newDname):
        self.dname=newDname

    def display(self):
        super().display()
        print(f'dog name={self.dname}')

p1=Person(8459464069,"reva","pune")
d1=Dog(8766085852,"swarda","pune","leo")

p1.display()
d1.display()
print('dog count =',Dog.dcount)
