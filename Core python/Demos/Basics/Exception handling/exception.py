import sys
try:
    no1 = int(input('Enter no1: '))
    no2 = int(input('Enter no2: '))

    print(no1 // no2)
except ZeroDivisionError as z:
    print('Division by zero',z)
except ValueError as v:
    print("Value Error as",v)
except Exception as e:
    print('i am in exception as',e)
else:
    print('there is no exception in your program')
finally:
    print('i am in finally block')
    sys.exit()
    print('i am god in python')
    print('i am god in java')
    