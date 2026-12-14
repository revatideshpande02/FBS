def binary_search(li,ele):
    beg =0
    end =len(li)-1

    while(beg<=end):
        print('beg=',beg)
        print('end=',end)
        mid = (beg+end)//2
        
        print('mid=',mid)
        if(ele == li[mid]):
            return mid
        elif(ele <= li[mid]):
            end = mid - 1
        elif(ele >= li[mid]):
            beg = mid + 1
    else:
        return -1

li =[10,20,30,40,50]
print('list =',li)
ele = int(input('Enter the element to search from list=='))
res = binary_search(li,ele)
if(res != -1):
    print(f'{ele} is found at index{res}')
else:
    print('element not found')