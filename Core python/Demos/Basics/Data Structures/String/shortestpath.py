path = input("Enter the path in the form od EWSN== ")
x = 0
y = 0
for pos in path:
    if pos == "N":
        y += 1
    elif pos == "S":
        y -= 1
    elif pos == "E":
        x += 1
    elif pos == "W":
        x -= 1
    else:
        print("Invalid Path")
        break
dist=((x**2)+(y**2))**0.5
print(f'The shortest distance of your path is {dist}')
