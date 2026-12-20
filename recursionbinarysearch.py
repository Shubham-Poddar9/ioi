def recursion(arr,l,r,x):
    if r>=l:
        mid=l+(r-l)//2

        if arr[mid]==x:
            return mid

        elif arr[mid]>x:
            return recursion(arr,l,mid-1,x)

        else:
            return recursion(arr,mid+1,r,x)

    else:
        return -1

arr=[2,4,6,76,560]
x=76
result=recursion(arr,0,len(arr)-1,x)
if result !=-1:
    print("element x is at ",x,result)

else:
    print("element is not found")