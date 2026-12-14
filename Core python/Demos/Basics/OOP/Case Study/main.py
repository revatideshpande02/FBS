from empmanage import EmpManage
class Main:
    def login():
        uid = input('Enter your username: ')
        pwd = input('Enter your password: ')
        if uid =="admin" and pwd =="reva":
            m=Main()
            m.showMenu()
        else:
            print('Invalid username or password')

    def showMenu(self):

        while True:
            print('1.Add Employee')
            print('2.display Employee')
            print('3.Search Employee')
            print('4.Update Employee')
            print('5.Delete Employee')
            print('6.Exit')
            em = EmpManage()
            choice = int(input('Enter your choice: '))
            if choice == 1:
                em.addemp()
                # print('Add Employee')
            elif choice == 2:
                em.displayemp()
                # print('Display Employee')
            elif choice == 3:
                em.searchemp()
                # print('Search Employee')
            elif choice == 4:
                em.updateemp()
                # print('Update Employee')
            elif choice == 5:
                em.deleteemp()
                # print('Delete Employee')
            elif choice == 6:

                print('Goodbye')
                break
            else:
                print('Invalid choice')

# m=Main()
# m.showMenu()
Main.login()