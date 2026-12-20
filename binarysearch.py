def binary(arr,l,r,x):
    while l<= r:
        mid=l+(r-l)//2
        if arr[mid]==x:
            return mid
        elif arr[mid]<x:
            l=mid+1
        else:
            r=mid-1

    return -1

arr=[2,5,6,88,100]
x=100

result=binary(arr,0,len(arr)-1,x)

if result !=-1:
    print("element x found at - ",x,result)

else:
    print("element not found")