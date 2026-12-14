#print the number in given range in reverse order by using recursion
# start =100
# end = 88

def rev(start,end):
    if start <= end:
        return
    print(start)
    rev(start-1,end)
rev(12,4)

