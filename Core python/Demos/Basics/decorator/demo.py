#Understand that your function is an object of function class
# def demo():
#     print("I am in demo")
# print(type(demo))

#2.we can store function in variable
# def demo():
#     print("i am in demo")
# x = demo()
# x()

#3.we can pass the function as an argument to another function
# def hii():
#     print("I am from hi")
# def usit(a):
#     print(a)
# usit(hii)


#4.we can return 1 function from another function

# def demo1():
#     print("I am from demo1")
#     def innerfunc():
#         print("I am from innerfunc")
#     return innerfunc
# result = demo1()
# result()



def outerFun(a):
    print("i am in decorator")
    def innerFun(*ar):
        print("Time started")
        a(*ar)
        print("Time stopped")
    return innerFun

@outerFun
def login():
    print("Login is done")
@outerFun
def logout():
    print("Logout is done")
@outerFun
def add(a,b):
    print(a+b)
res=outerFun(login)
res()
res = outerFun(logout)
res()

login()
logout()
add(12,3)



#5. closure
#
# def func1(a):
#     print("first func:",a)
#     def func2():
#         print("second func:",a)
#     return func2
# res = func1(65000)
# res()

#decorator ->Wrapper

# def auth():
#     print("Authentication is done")
#
# def decorator(a):
#     print("I am in decorator")
#     def wrapper(*ar):
#         print("Time started")
#         print("before calling")
#         a(*ar)
#         print("Time stop")
#         print("after calling")
#     return wrapper

# @decorator
# def auth():
#     print("Authentication is done")
# auth()
#
# @decorator
# def sub(a,b):
#     print(f"subtraction = {a-b}")
# sub(12,4)
# res = decorator(auth)
# res()


