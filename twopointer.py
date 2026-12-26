def pointer(a,b,c):
    i=0
    j=b-1

    while(i<j):
        if(a[i]+a[j]==c):
            return(a[i],a[j])

        elif(a[i]+a[j]<c):
            i+=1

        else:
            j-=1
    return 0
arr=[1,3,6,8,13,16,20]
d=len(arr)
e=26
print(pointer(arr,d,e))