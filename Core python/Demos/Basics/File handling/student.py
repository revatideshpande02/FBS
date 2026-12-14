import pickle
class student:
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
        print(f'Roll no : {self.id}\nName : {self.name}')
        print("---------")
    def __str__(self):
        return f'Roll no : {self.id}\nName : {self.name}'

s1 = student(1,"Revati")
s2 = student(2,"Joey")
# s1.display()
# s2.display()

# li=[s1,s2]
# f = open("student.txt", "w")
# for i in li:
#     print(i)
#     f.write(f"Roll no: {i.id}\n")
#     f.write(f"Name: {i.name}\n")
# f.close()


# f=open("demo2.dat",'wb+')
# li=[str(s1),str(s2)]
# pickle.dump(li,f)
# f.seek(0)
# d=pickle.load(f)
# print(d)

f=open("demo2.dat",'wb+')
li=[s1,s2]
pickle.dump(li,f)
f.seek(0)
d=pickle.load(f)
for i in d:
    i.display()



# f = open("demo.dat",'ab')
# pickle.dump(s1,f)
# pickle.dump(s2,f)
# f=open("demo.dat",'rb+')
# d = pickle.load(f)
# d.display()
# d1=pickle.load(f)
# d1.display()


