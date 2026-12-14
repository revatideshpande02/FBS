# li=[]
# for i in range(1,100000000):
#     li.append(i)
# print(li)
 # jeva aplyala pahije teva apan 1 1 values gheu shkto
def demo():
    for i in range(1,11):
        yield i
d = demo()
print(next(d))
print(next(d))
print(next(d))