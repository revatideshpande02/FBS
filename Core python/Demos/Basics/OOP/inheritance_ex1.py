class doctor:
    
    def __init__(self,did ,dname , dspecial):
        self.did = did
        self.dname = dname
        self.dspecial = dspecial
        
    def getDid(self):
        return self.did
    def setDid(self,newDid):
        self.did = newDid

    def getDname(self):
        return self.dname
    def setDname(self,newDname):
        self.dname = newDname

    def getDspecial(self):
        return self.dspecial
    def setDspecial(self,newDspecial):
        self.dspecial = newDspecial

    def display(self):
        # print(f'===Doctors details===')
        print(f'doctor id ={self.did} | doctor name ={self.dname} | specialization ={self.dspecial}')

class Patient(doctor):
    pcount =0
    def __init__(self,did,dname,dspecial,pname,disease):
        super().__init__(did,dname,dspecial)
        self.pname = pname
        self.disease = disease
        Patient.pcount+=1

    def getPname(self):
        return self.pname
    def setPname(self,newPname):
        self.pname = newPname

    def getDisease(self):
        return self.disease
    def setDisease(self,newDisease):
        self.disease = newDisease

    def display(self):
        super().display()
        # print(f'===Patient Details===')
        print(f'patient name ={self.pname} | Disease={self.disease}')

d1 = doctor(101,"bhakti","gynac")
p1 = Patient(102,"bhakti","Heart","Revati","Heart attack")
p2 = Patient(103,"Reva","homeopath","Rupali","fever")

# d1.display()
p1.display()
p2.display()
print('Patient count =',Patient.pcount)