class Player:
    def __init__(self,state,jrno,name,matches):
        self.state=state
        self.jrno =jrno
        self.name = name 
        self.matches = matches

    def getState(self):
        return self.state
    def setState(self,newState):
        self.state = newState

    def getJrno(self):
        return self.jrno
    def setJrno(self,newJrno):
        self.jrno = newJrno

    def getName(self):
        return self.name
    def setName(self,newName):
        self.name = newName

    def getMatches(self):
        return self.matches
    def setMatches(self,newMatches):
        self.matches=newMatches

    def display(self):
        print(f'')