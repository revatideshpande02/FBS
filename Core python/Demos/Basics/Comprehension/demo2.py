li = []
for i in range(11, 26):
    li.append((i, i*i))
print(dict(li))


dic={}
for i in range(11, 26):
    dic[i] = i*i
print(dic)

#comprehension🫡📃
dic={i:i*i for i in range(11, 26) if i %2!=0}
print(dic)