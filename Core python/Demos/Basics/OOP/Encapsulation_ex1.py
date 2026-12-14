class Patient:
    def __init__(self,id,name,age,bloodgrp,gender):
        self.id = id
        self.name = name
        self.age = age
        self. bloodgrp = bloodgrp
        self.gender = gender

    def getId(self):
        return self.id
    def setId(self,newID):
        self.id = newID

    def getName(self):
        return self.name
    def setName(self,newName):
        self.name = newName

    def getAge(self):
        return self.age
    def setAge(self,newAge):
        self.age = newAge

    def getBloodgrp(self):
        return self.bloodgrp
    def setbloodgrp(self,newbloodgrp):
        self.bloodgrp = newbloodgrp

    def getGender(self):
        return self.gender
    def setGender(self,newGender):
        self.gender=newGender


    def display(self):
        print(f'Id: {self.id} Name: {self.name} Age: {self.age} BloodGroup: {self.bloodgrp} gender: {self.gender} ')


p1 = Patient(1,"Revati",21,"O+" ,"Female")
p2 = Patient(2,"Aditi",22,"O-","Female")
p3 = Patient(3,"Ishwari",23,"C+","Male")

p1.display()
p2.display()
p3.display()
