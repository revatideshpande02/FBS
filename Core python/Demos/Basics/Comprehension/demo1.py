li =[1,22,24,56,33,21]
newlist =[]
print(li)
for i in li:
    if i %2 ==0:
        newlist.append("Even")
    else:
        newlist.append("Odd")
print(newlist)

