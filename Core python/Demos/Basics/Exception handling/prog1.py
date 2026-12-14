# write a program to add number in a list by taking input from user and handle it by the exception

list = []
try:

    n = int(input("Enter number of elements you want to add in list: "))
    # list = [0]*number
    for i in range(n):
        number = int(input("Enter number: "))
        list.append(number)
        # list[i] = number
        # list[i] +=number

    print("The list is now ", list)

except ValueError:
    print("Please enter a valid number")
