class Student:
    def __init__(self,rollno , name , marks):
        self.rollno = rollno
        self.name = name
        self.marks = marks

    def getRollno(self):
        return self.rollno
    def setRollno(self,newRollno):
        self.rollno=newRollno

    def getName(self):
        return self.name
    def setName(self,newName):
        self.name=newName

    def getMarks(self):
        return self.marks
    def setMarks(self,newMarks):
        self.name=newMarks

    def display(self):
        print(f'Roll no : {self.rollno} Name : {self.name} Marks : {self.marks}')

s1 = Student(1 , "Revati" , 99)
s2 = Student(2 , "Aishwarya" , 78)

s1.display()
s2.display()

print(s1.getName())
print(s2.setName("Vikas"))
print(s2.getName())