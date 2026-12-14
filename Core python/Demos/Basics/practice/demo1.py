li =[1,22,24,56,33,21]
newlist =[]
print(li)
for i in li:
    if i %2 ==0:
        newlist.append("Even")
    else:
        newlist.append("Odd")
print(newlist)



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
