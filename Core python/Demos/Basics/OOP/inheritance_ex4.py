class Car:
    def __init__(self,cid,cname,company):
        self.cid = cid
        self.cname = cname
        self.company = company

    def getCid(self):
        return self.cid
    def setCid(self,newcid):
        self.cid=newcid

    def getcname(self):
        return self.cname
    def setcname(self,newcname):
        self.cname = newcname

    def getcompany(self):
        return self.company
    def setcompany(self,newc):
        self.company=newc

    def display(self):
        print(f'car name={self.cname} | car id={self.cid} | company={self.company}')

class Owner(Car):
    def __init__(self,cid,cname,company,Oname):
        super().__init__(cid,cname,company)
        self.Oname = Oname

    def getOwner(self):
        return self.Oname
    def setOwner(self,newOname):
        self.Oname = newOname
        
    def display(self):
        super().display()
        print(f'Owner name={self.Oname}')  

c1 = Car(101010,"BMW M4","BMW")
Ow = Owner(1010283,"WagonR","Maruti Suzuki","Vikas Deshpande")

c1.display()
Ow.display()