import sys

li=[i for i in range(1,10000)]
li2 = (i for i in range(1,10000))
print(sys.getsizeof(li))
print(sys.getsizeof(li2))


#li2 is generator comprehension so it is taking less memory as compared to list ...so it is convenient