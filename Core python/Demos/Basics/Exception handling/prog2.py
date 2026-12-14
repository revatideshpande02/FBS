from userdefineexception import Ageerr
try:
    age = int(input('Enter age:'))
    if age<=18:
        raise Ageerr(age)
    else:
        print('eligible for coding')

except Ageerr as a:
    print(a)
except Exception as e:
    print(e)


