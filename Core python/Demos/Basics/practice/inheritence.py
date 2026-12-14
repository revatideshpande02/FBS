class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def getname(self):
        return self.name
    def setname(self,newname):
        self.name = newname

    def getage(self):
        return self.age
    def setage(self,newage):
        self.age = newage

    def display_person(self):
        print(f'name = {self.name} age = {self.age}')

class student(person):
    def __init__(self,name,age,rollno,marks):
        super().__init__(name,age)
        self.rollno = rollno
        self.marks = marks

    def getroll(self):
        return self.rollno
    def setroll(self,newroll):
        self.rollno = newroll

    def getmarks(self):
        return self.marks
    def setmarks(self,newmarks):
        self.marks = newmarks

    def display(self):
        self.display_person()
        print(f'rollno = {self.rollno} marks = {self.marks}')

class teacher(person):
    def __init__(self,name,age,subject ,salary):
        super().__init__(name,age)
        self.subject = subject
        self.salary = salary

    def getsubject(self):
        return self.subject
    def setsubject(self,newsubject):
        self.subject = newsubject

    def getsalary(self):
        return self.salary
    def setsalary(self,newsalary):
        self.salary = newsalary

    def display(self):
        self.display_person()
        print(f'subject = {self.subject} salary = {self.salary}')

s1 =student("Reva",22,'004',99)
print('----Student details-----')
s1.display()
t1 = teacher('ishwari',211,'maths',85000)
print('----Teacher details-----')
t1.display()

p1 = person('adt',24)
print('----Person details-----')
p1.display_person()



