list = []
n = int(input("Enter the number of strings "))

for i in range(n):
    s = input("Enter string:")
    list.append(s)

upper_list =[s.upper() for s in list]

print("Original list: ",list)
print("Uppercase list: ",upper_list)