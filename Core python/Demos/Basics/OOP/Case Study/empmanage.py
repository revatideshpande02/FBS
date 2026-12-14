from hr import Hr
from dev import Dev
class EmpManage:
    empdetails ={ }
    def addemp(self):
        emp = None
        eid = int(input('Enter emp id: '))
        if eid in EmpManage.empdetails:
            print("Employee already exists")
        else:
            ename = input('Enter emp name: ')
            sal=float(input('Enter emp sal: '))
            ch = int(input('1.HR\n2.Dev '))
            if ch == 1:
                com=float(input('Enter emp commission for HR: '))
                emp = Hr(eid,ename,sal,com)
            elif ch == 2:
                bonus =float(input('Enter emp bonus for Dev: '))
                emp = Dev(eid,ename,sal,bonus)
            else:
                print("Invalid choice")
            EmpManage.empdetails[eid] = emp
            print('Employee added successfully')

    def displayemp(self):
        if not EmpManage.empdetails:
            print('Employee does not exist')
        else:
            for value in EmpManage.empdetails.values():
                print(f'{value}')

    def searchemp(self):
        eid = int(input('Enter emp id: '))
        if eid in EmpManage.empdetails:
            print(EmpManage.empdetails[eid])
        else:
            print('not Found')
    def updateemp(self):
        eid = int(input('Enter emp id: '))
        if eid in EmpManage.empdetails:
            newname = input('Enter new emp name: ')
            EmpManage.empdetails[eid].setName(newname)
            print('Employee updated successfully')
            # newsal = float(input('Enter new emp sal: '))
            # EmpManage.empdetails[eid].setSal(newsal)
            # print('Employee updated successfully')


    def deleteemp(self):
        eid = int(input('Enter emp id: '))
        if eid in EmpManage.empdetails:
            print(f'Employee with {eid} deleted successfully')
            del EmpManage.empdetails[eid]
        else:
            print('Employee does not exist')
