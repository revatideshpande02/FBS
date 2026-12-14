import math
# print(math.pi)
# print(math.sqrt(16))
# print(math.pow(12,2))#first parameter no 2nd is raised to the power
# print(math.floor(9,4))
# print(math.cell(9,4))

# print(math.sin(0))
# print(math.tan(45))

import random
# print(random.random())
# print(random.randint(12))
#print(random.randrange(12,14))
# li=["Virat","msd","rohit","hardik","rahul"]
# print(random.choice(li))
# li=[12,45,66,33,22]
# print(li)
# random.shuffle(li)
# print(li)

import statistics
li=[10,70,50,20]
# print(statistics.mean(li))
# print(statistics.median)
# print(statistics.mode(li))
# print(statistics.stdev(li))
# print(statistics.variance(li))


# import datetime
# d=datetime.datetime.now()
# # print(d)
# # print(d.date())
# # print(d.time())

# import time
# # print(time.time())
# # print(time.ctime())



# for i in range(1,10):
#     print(i)
#     time.sleep(1)

import os
# print(os.getcwd())
# print(os.listdir())
# print(os.mkdir("abc.txt"))

import sys
#print(sys.version)
#print(sys.platform)
#print(sys.path)
try:
    print("I am in Try")
finally:
    sys.exit()
    print("I am ,in finally")