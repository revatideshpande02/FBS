# def add():
#     try:
#         print(10//2)
#         return 2
#     except Exception as e:
#         print(e)
#     finally:
#         print("i am in finally")
# add()
#
# try:
#     print("Try")
#     raise ValueError("Oops Dangerrrrr...")
# except Exception as e:
#     print(e)


try:
    try:
        print(10//0)
    except Exception as e:
        print("Inner Exception")
        print(e)
except Exception as e:
    print("outer Exception")
    print(e)