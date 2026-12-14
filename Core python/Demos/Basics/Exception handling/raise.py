try:
    no1 = int(input('Enter no1: '))
    no2 = int(input('Enter no2: '))
    if no2<=0:
        raise Exception('you cant divide a number by zero')
    else:
        print(no1 // no2)
except Exception as e:
    print(e)