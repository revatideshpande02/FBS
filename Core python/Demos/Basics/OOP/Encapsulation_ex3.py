class home:
    def __init__(self,houseName,totalpeople,rooms):
        self.houseName=houseName
        self.totalpeople = totalpeople
        self.rooms = rooms

    def gethouseName(self):
        return self.houseName
    def sethouseName(self,newhouseName):
        self.houseName = newhouseName

    def getrooms(self):
        return self.rooms
    def setrooms(self,newrooms):
        self.rooms = newrooms

    def gettotalpeople(self):
        return self.totalpeople
    def totalpeople(self,totalPeople):
        self.totalpeople = totalPeople

    def display(self):
        print(f'house name:{self.houseName} total people: {self.totalpeople} total rooms: {self.rooms}')

h1 = home("veer",4,4)

h1.display()