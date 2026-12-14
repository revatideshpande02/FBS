class Home:
    def __init__(self,hname,bhk,peoples):
        self.hname = hname
        self.bhk = bhk
        self.peoples = peoples

    def getHname(self):
        return self.hname
    def setHname(self,newhnm):
        self.hname = newhnm

    def getBhk(self):
        return self.bhk
    def setBhk(self,newbhk):
        self.bhk = newbhk

    def getPeople(self):
        return self.peoples
    def setPeople(self,newppl):
        self.peoples = newppl

    def display(self):
        print(f'home name={self.hname} | bhk={self.bhk} | total People={self.peoples}')


class Owner(Home):
    def __init__(self,hname,bhk,peoples,Oname):
        super().__init__(hname,bhk,peoples)
        self.Oname = Oname

    def getOwner(self):
        return self.Oname
    def setOwner(self,newOname):
        self.Oname = newOname
        
    def display(self):
        super().display()
        print(f'Owner name={self.Oname}')

h=Home("Veer",3,5)
O=Owner("dhruv",2,5,"RUPALI")    

h.display()
O.display()