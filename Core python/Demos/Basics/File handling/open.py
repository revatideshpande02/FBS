# f = open("abc.txt",'r')
# # d = f.read()
# # d = f.readline()
# d = f.readlines()
# print(d)

# in w mode everything will remove(adhicha data) before writing in .txt file
# f = open("abc.txt",'w')
# f.write("JOEY IS VERY GOOD BOY\n")
# f.writelines(["JOEY EATS PEDIGREE\n","HE LOVES TO PLAY HIS TOYS"])

# in append mode text will add at the end of the file
# f = open("abc.txt",'a')
# f.write("\nJOEY LOVES ME SO MUCH")

# With exception
# try:
#     with open("abc.txt","r")as f:
#         print(f.read())
# except Exception as e:
#     print("File name is invalid...",e)

# r+ mode with tell and seek

# f = open("abcd.txt",'r')
# print(f.read())
# print(f.tell())
# f.seek(10)
# f.write("\nBye World nice to meet you")


# with open("abcd.txt",'w+') as f:
#     f.writelines(["I am good in java","\n I am good in python"])
#     print(f.tell())
#     f.seek(0)
#     d=f.read()
#     print(d)

f = open("abcd.txt",'a+')
print(f.tell())
f.seek(0)
print(f.read())